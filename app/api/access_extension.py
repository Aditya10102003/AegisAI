from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.models import (
    Employee,
    AccessExtension,
    AccessUsage,
    RiskProfile,
)

from app.services.access_extension_ai import (
    evaluate_extension,
)

router = APIRouter()

@router.post("/evaluate-extension")
def evaluate_extension_request(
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

    extension = (
        db.query(AccessExtension)
        .filter(
            AccessExtension.employee_id
            == employee.id
        )
        .first()
    )

    usage = (
        db.query(AccessUsage)
        .filter(
            AccessUsage.employee_id
            == employee.id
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
    answer = evaluate_extension(
        employee_name=
        f"{employee.first_name} "
        f"{employee.last_name}",

        group_name=
        extension.group.name,

        risk_level=
        risk.risk_level
        if risk else "LOW",

        last_used=
        usage.last_used.strftime("%Y-%m-%d"),

        access_count=
        usage.access_count,

        reason=
        extension.business_reason,
    )
    return {
        "employee":
            employee.employee_id,

        "group":
            extension.group.name,

        "assessment":
            answer,
    }