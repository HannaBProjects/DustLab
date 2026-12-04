from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Measurement
from app.schemas import MeasurementResponse
from app.routers.users import require_user

router = APIRouter(prefix="/api/measurements", tags=["Measurements"])

@router.get(
    "/history",
    response_model=list[MeasurementResponse],
    dependencies=[Depends(require_user)],
)
def measurement_history(
    db: Annotated[Session, Depends(get_db)],
):
    statement = (
        select(Measurement)
        .order_by(Measurement.measured_at.desc(), Measurement.id.desc())
        .limit(100)
    )

    return db.scalars(statement).all()