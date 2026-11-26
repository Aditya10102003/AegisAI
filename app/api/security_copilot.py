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

from app.services.security_copilot import (
    ask_security_copilot,
)

router = APIRouter()

@router.post("/security-copilot")
def security_copilot(
    employee_id: str,
    question: str,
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

    policy_text = "\n\n".join(
        [
            policy["content"]
            for policy in policies
        ]
    )

    answer = ask_security_copilot(
        employee_id=employee.employee_id,
        risk_score=profile.risk_score,
        risk_level=profile.risk_level,
        incidents=incident_types,
        policies=policy_text,
        question=question,
    )

    return {
        "employee": employee.employee_id,
        "question": question,
        "answer": answer,
    }