from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models import (
    SecurityIncident,
    Employee,
)

router = APIRouter()

from app.models import RiskProfile
from app.services.incident_risk import (
    get_incident_score,
)

@router.post("/security-incidents")
def create_security_incident(
    employee_id: str,
    incident_type: str,
    severity: str,
    description: str,
    db: Session = Depends(get_db)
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

    incident = SecurityIncident(
        employee_id=employee.id,
        incident_type=incident_type,
        severity=severity,
        description=description,
    )

    

    risk_profile = (
        db.query(RiskProfile)
        .filter(
            RiskProfile.employee_id
            == employee.id
        )
        .first()
    )

    if not risk_profile:

        risk_profile = RiskProfile(
            employee_id=employee.id,
            risk_score=0,
            incident_count=0,
            risk_level="LOW",
        )

        db.add(risk_profile)
        db.flush()

    risk_profile.incident_count += 1

    risk_profile.risk_score += get_incident_score(
        incident_type,
        severity,
    )

    if risk_profile.risk_score < 30:
        risk_profile.risk_level = "LOW"

    elif risk_profile.risk_score < 70:
        risk_profile.risk_level = "MEDIUM"

    else:
        risk_profile.risk_level = "HIGH"

    db.add(incident)
    db.commit()
    db.refresh(incident)

    return {
        "incident_id": str(incident.id),
        "incident_type": incident.incident_type,
    }


@router.get("/security-incidents")
def get_security_incidents(
    db: Session = Depends(get_db)
):
    incidents = (
        db.query(SecurityIncident)
        .all()
    )

    return [
        {
            "id": str(i.id),
            "incident_type": i.incident_type,
            "severity": i.severity,
            "description": i.description,
            "timestamp": i.timestamp,
        }
        for i in incidents
    ]

