from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models import (
    Employee,
    SecurityIncident,
    RiskProfile,
)

from app.services.recommendation import (
    generate_recommendation,
)

from app.services.rag_service import (
    answer_question,
)

router = APIRouter()

@router.get("/rag-query")
def rag_query(
    employee_id: str,
    question: str,
    db: Session = Depends(get_db),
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
        i.incident_type
        for i in incidents
    ]

    recommendation = (
        generate_recommendation(
            profile.risk_score,
            profile.risk_level,
        )
    )

    answer = answer_question(
        employee_id=employee.employee_id,
        question=question,
        incidents=incident_types,
        risk_level=profile.risk_level,
        recommendation=
            recommendation["recommendation"],
    )

    return {
        "question": question,
        "answer": answer,
    }