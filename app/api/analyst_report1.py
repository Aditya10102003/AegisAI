from fastapi import (
    APIRouter,
    Depends,
)

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models import (
    Employee,
    RiskProfile,
    SecurityIncident,
    GroupMembership,
    GroupResource,
    AccessRevocation,
)

from app.services.analyst_report import (
    generate_llm_analyst_report,
)

router = APIRouter()
@router.get("/analyst-report1")

def security_assessment(
    employee_id: str,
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

    memberships = (
        db.query(GroupMembership)
        .filter(
            GroupMembership.employee_id
            == employee.id
        )
        .all()
    )

    revocations = (
        db.query(AccessRevocation)
        .filter(
            AccessRevocation.employee_id
            == employee.id
        )
        .all()
    )

    groups = [
        m.group.name
        for m in memberships
    ]

    resources = []

    for membership in memberships:

        mappings = (
            db.query(GroupResource)
            .filter(
                GroupResource.group_id
                == membership.group.id
            )
            .all()
        )

        resources.extend(
            [
                r.resource.name
                for r in mappings
            ]
        )
    report = generate_llm_analyst_report(
        employee_name=
        f"{employee.first_name} "
        f"{employee.last_name}",

        risk_score=
        risk.risk_score,

        risk_level=
        risk.risk_level,

        groups=groups,

        resources=resources,

        incidents=[
            i.incident_type
            for i in incidents
        ],

        revocations=[
            {
                "group":
                r.group.name,

                "reason":
                r.reason,
            }
            for r in revocations
        ],
    )

    return {
        "employee":
        f"{employee.first_name} "
        f"{employee.last_name}",

        "report":
        report,
    }