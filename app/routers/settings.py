import math
import secrets
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import AlertSettings, User
from app.routers.users import get_current_user


router = APIRouter(tags=["Settings"])

templates = Jinja2Templates(
    directory=str(Path(__file__).resolve().parent.parent / "templates")
)

@router.get("/settings", response_class=HTMLResponse)
def settings_page(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[User | None, Depends(get_current_user)],
):
    if user is None:
        return RedirectResponse(url="/users/login", status_code=303)

    settings = db.get(AlertSettings, 1)
    threshold = settings.threshold if settings else 15.0
    csrf_token = request.session.get("csrf_token")

    if not csrf_token:
        csrf_token = secrets.token_urlsafe(32)
        request.session["csrf_token"] = csrf_token

    return templates.TemplateResponse(
        request=request,
        name="pages/settings.html",
        context={
            "user": user,
            "threshold": threshold,
            "csrf_token": csrf_token,
        },
    )

@router.post("/settings")
def save_settings(
    request: Request,
    threshold: Annotated[float, Form()],
    csrf_token: Annotated[str, Form()],
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[User | None, Depends(get_current_user)],
):
    if user is None:
        return RedirectResponse(url="/users/login", status_code=303)

    saved_token = request.session.get("csrf_token")
    if not saved_token or not secrets.compare_digest(
        csrf_token.encode(), saved_token.encode()
    ):
        raise HTTPException(status_code=403, detail="Invalid form token")

    if not math.isfinite(threshold) or threshold < 0:
        raise HTTPException(status_code=400, detail="Invalid threshold")

    settings = db.get(AlertSettings, 1)

    if settings is None:
        settings = AlertSettings(id=1, threshold=threshold)
        db.add(settings)
    else:
        settings.threshold = threshold

    db.commit()

    return RedirectResponse(url="/settings?saved=1", status_code=303)