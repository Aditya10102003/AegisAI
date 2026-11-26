from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import (
    Employee,
    RiskProfile,
)

from app.services.recommendation import (
    generate_recommendation,
)

router = APIRouter()


@router.get(
    "/recommendations/{employee_id}"
)
def get_recommendation(
    employee_id: str,
    db: Session = Depends(get_db)
):
    employee = (
        db.query(Employee)
        .filter(
            Employee.employee_id
            == employee_id
        )
        .first()
    )

    if not employee:
        return {
            "error": "Employee not found"
        }

    profile = (
        db.query(RiskProfile)
        .filter(
            RiskProfile.employee_id
            == employee.id
        )
        .first()
    )

    if not profile:
        return {
            "error": "Risk profile not found"
        }

    recommendation = (
        generate_recommendation(
            profile.risk_score,
            profile.risk_level,
        )
    )

    return {
        "employee_id": employee_id,
        "risk_score": profile.risk_score,
        "risk_level": profile.risk_level,
        **recommendation,
    }