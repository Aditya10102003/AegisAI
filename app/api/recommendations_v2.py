from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models import (
    Employee,
    Resource,
    RiskProfile,
)

from app.services.recommendation_v2 import (
    generate_advanced_recommendation,
)

router = APIRouter()

@router.get(
    "/ai-recommendation"
)
def ai_recommendation(
    employee_id: str,
    resource_name: str,
    action: str,
    db: Session = Depends(get_db),
):
    employee = (
        db.query(Employee)
        .filter(
            Employee.employee_id == employee_id
        )
        .first()
    )

    if not employee:
        return {
            "error": "Employee not found"
        }

    resource = (
        db.query(Resource)
        .filter(
            Resource.name == resource_name
        )
        .first()
    )

    if not resource:
        return {
            "error": "Resource not found"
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

    result = (
        generate_advanced_recommendation(
            risk_score=profile.risk_score,
            incident_count=profile.incident_count,
            department=employee.department.name,
            action=action,
            resource_sensitivity=
                resource.sensitivity_level.value,
        )
    )

    return {
        "employee": employee.employee_id,
        "risk_score": profile.risk_score,
        "risk_level": profile.risk_level,
        **result,
    }