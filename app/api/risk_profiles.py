from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import (
    RiskProfile,
)

router = APIRouter()


@router.get("/risk-profiles")
def get_risk_profiles(
    db: Session = Depends(get_db)
):
    profiles = (
        db.query(RiskProfile)
        .all()
    )

    return [
        {
            "employee_id": str(
                profile.employee_id
            ),
            "risk_score": profile.risk_score,
            "risk_level": profile.risk_level,
            "incident_count": profile.incident_count,
        }
        for profile in profiles
    ]