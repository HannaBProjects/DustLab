import os
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware

from app.database import Base, engine, get_db
from app.models import DeviceAlertStatus, Measurement, User
from app.schemas import MeasurementResponse
from app.routers import readings, settings, users


Base.metadata.create_all(bind=engine)

app = FastAPI(title="DustLab")
app.add_middleware(
    SessionMiddleware,
    secret_key=os.environ["DUSTLAB_SESSION_SECRET"],
    https_only=os.environ.get("DUSTLAB_HTTPS_ONLY", "1") == "1",
    same_site="lax",
    max_age=8 * 60 * 60,
)
app.include_router(readings.router)
app.include_router(users.router)
app.include_router(settings.router)
app.mount(
    "/static",
    StaticFiles(directory=str(Path(__file__).parent / "static")),
    name="static",
)

templates = Jinja2Templates(
    directory=str(Path(__file__).parent / "templates")
)


def get_latest_measurement(db: Session):
    statement = (
        select(Measurement)
        .order_by(
            Measurement.measured_at.desc(),
            Measurement.id.desc(),
        )
        .limit(1)
    )
    return db.scalar(statement)


@app.get(
    "/api/measurements/latest",
    response_model=MeasurementResponse,
     dependencies=[Depends(users.require_user)],
)
def latest_measurement(
    db: Annotated[Session, Depends(get_db)],
):
    measurement = get_latest_measurement(db)

    if measurement is None:
        raise HTTPException(
            status_code=404,
            detail="No measurements available",
        )

    return measurement


@app.get("/api/dashboard", dependencies=[Depends(users.require_user)])
def dashboard_data(db: Annotated[Session, Depends(get_db)]):
    measurement = get_latest_measurement(db)
    status = db.get(DeviceAlertStatus, 1)
    now = datetime.now(UTC).replace(tzinfo=None)
    is_fresh = status is not None and timedelta(0) <= now - status.updated_at <= timedelta(seconds=30)
    return {
        "measurement": MeasurementResponse.model_validate(measurement).model_dump(mode="json") if measurement else None,
        "alert": {"active": status.active, "threshold": status.threshold} if is_fresh else None,
    }


@app.get("/", response_class=HTMLResponse)
def dashboard(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[User | None, Depends(users.get_current_user)],
):
    if user is None:
        return RedirectResponse(url="/users/login", status_code=303)

    measurement = get_latest_measurement(db)

    return templates.TemplateResponse(
        request=request,
        name="pages/dashboard.html",
        context={"measurement": measurement, "user": user},
    )

@app.get("/history", response_class=HTMLResponse)
def history(
    request: Request,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[User | None, Depends(users.get_current_user)],
):
    if user is None:
        return RedirectResponse(url="/users/login", status_code=303)

    measurements = readings.measurement_history(db)

    return templates.TemplateResponse(
        request=request,
        name="pages/history.html",
        context={"measurements": measurements, "user": user},
    )
