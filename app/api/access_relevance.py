from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models import (
    Employee,
    GroupMembership,
    RiskProfile,
    SecurityIncident,
    AccessGroup,
)

from app.services.access_relevance import (
    evaluate_access_request,
)

from app.models import (
    AccessRevocation
)

router = APIRouter()

@router.post(
    "/evaluate-access-request"
)
def evaluate_request(
    employee_id: str,
    group_name: str,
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

    memberships = (
        db.query(GroupMembership)
        .filter(
            GroupMembership.employee_id
            == employee.id
        )
        .all()
    )

    groups = [
        m.group.name
        for m in memberships
    ]

    risk = (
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
    answer = evaluate_access_request(
        employee_name=
            f"{employee.first_name} "
            f"{employee.last_name}",
        current_groups=groups,
        requested_group=group_name,
        risk_level=
            risk.risk_level
            if risk else "LOW",
        incidents=[
            i.incident_type
            for i in incidents
        ],

        revocations=[
            {
                "group": r.group.name,
                "reason": r.reason,
            }
            for r in revocations
        ],
    )

    return {
        "employee":
            employee.employee_id,
        "requested_group":
            group_name,
        "assessment":
            answer,
    }