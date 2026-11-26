from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models import (
    Employee,
    RiskProfile,
    SecurityIncident,
)

from app.services.policy_reasoning import (
    get_relevant_policies,
)

from app.services.recommendation import (
    generate_recommendation,
)

from app.services.explanation_generator import (
    generate_risk_explanation,
)

router = APIRouter()

@router.get(
    "/explain-risk/{employee_id}"
)
def explain_risk(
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

    incidents = (
        db.query(SecurityIncident)
        .filter(
            SecurityIncident.employee_id
            == employee.id
        )
        .all()
    )

    incident_types = [
        incident.incident_type
        for incident in incidents
    ]

    policies = get_relevant_policies(
        incident_types
    )

    recommendation = generate_recommendation(
        profile.risk_score,
        profile.risk_level,
    )

    explanation = generate_risk_explanation(
        employee.employee_id,
        profile.risk_level,
        incident_types,
        recommendation["recommendation"],
        policies,
    )

    return {
        "employee": employee.employee_id,
        "risk_score": profile.risk_score,
        "risk_level": profile.risk_level,
        "incidents": incident_types,
        "policy_references": [
            p["policy_name"]
            for p in policies
        ],
        "recommendation":
            recommendation["recommendation"],
        "explanation":
            explanation,
    }