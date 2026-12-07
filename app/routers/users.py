from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import Annotated

from fastapi import Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from pwdlib import PasswordHash
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User


router = APIRouter(prefix="/users", tags=["Users"])

templates = Jinja2Templates(
    directory=str(Path(__file__).resolve().parent.parent / "templates")
)


@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="account/login.html",
    )

def get_current_user(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
):
    user_id = request.session.get("user_id")

    if user_id is None:
        return None

    return db.get(User, user_id)


def require_user(
    user: Annotated[User | None, Depends(get_current_user)],
):
    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Sign in required",
        )

    return user

@router.post("/login")
def login(
    request: Request,
    username: Annotated[str, Form()],
    password: Annotated[str, Form()],
    db: Annotated[Session, Depends(get_db)],
):
    user = db.scalar(
        select(User).where(User.username == username)
    )

    password_hash = PasswordHash.recommended()

    if user is None or not password_hash.verify(password, user.password_hash):
        return templates.TemplateResponse(
            request=request,
            name="account/login.html",
            context={"error": "Incorrect username or password.", "username": username},
            status_code=401,
        )

    request.session.clear()
    request.session["user_id"] = user.id

    return RedirectResponse(url="/", status_code=303)

@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/users/login", status_code=303)
