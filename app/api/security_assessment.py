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

#from app.services.analyst_report import (
#   generate_analyst_report,
#)

from app.services.analyst_report import (
    generate_rule_based_report,
)

from app.services.policy_assessment import (
    generate_policy_assessment,
)

router = APIRouter()


@router.get("/security-assessment/{employee_id}")
def security_assessment(
    employee_id: str,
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

    profile = (
        db.query(RiskProfile)
        .filter(
            RiskProfile.employee_id == employee.id
        )
        .first()
    )

    incidents = (
        db.query(SecurityIncident)
        .filter(
            SecurityIncident.employee_id == employee.id
        )
        .all()
    )

    incident_types = [
        incident.incident_type
        for incident in incidents
    ]

    recommendation = (
        generate_recommendation(
            profile.risk_score,
            profile.risk_level,
        )
    )

    report = generate_rule_based_report(
        employee_id=employee.employee_id,
        risk_score=profile.risk_score,
        risk_level=profile.risk_level,
        incidents=incident_types,
        recommendation=
            recommendation["recommendation"],
    )
    policies = get_relevant_policies(
        incident_types
    )

    assessment = generate_policy_assessment(
        report,
        policies,
    )

    return {
        "employee": employee.employee_id,
        "assessment": assessment,
    }