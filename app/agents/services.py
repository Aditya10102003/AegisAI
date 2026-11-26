from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models import (
    Employee,
    RiskProfile,
    SecurityIncident,
)

from app.models import (
    AccessRevocation,
)


def get_risk_context(
    employee_id,
):
    db: Session = SessionLocal()

    try:
        employee = (
            db.query(Employee)
            .filter(
                Employee.employee_id
                == employee_id
            )
            .first()
        )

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
        return {
            "risk_score":
                profile.risk_score,

            "risk_level":
                profile.risk_level,

            "incident_count":
                len(incidents),
        }

    finally:
        db.close()

def get_revocation_context(
    employee_id,
):
    db: Session = SessionLocal()

    try:

        employee = (
            db.query(Employee)
            .filter(
                Employee.employee_id
                == employee_id
            )
            .first()
        )

        revocations = (
            db.query(
                AccessRevocation
            )
            .filter(
                AccessRevocation.employee_id
                == employee.id
            )
            .all()
        )
        return [
            {
                "group":
                r.group.name,

                "reason":
                r.reason,
            }
            for r in revocations
        ]

    finally:
        db.close()