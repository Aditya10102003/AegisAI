import os
import sys

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            ".."
        )
    )
)

from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models import (
    Employee,
    AccessGroup,
    AccessRevocation,
)

def seed_revocations():

    db: Session = SessionLocal()

    try:

        employee = (
            db.query(Employee)
            .filter(
                Employee.employee_id
                == "EMP001"
            )
            .first()
        )

        group = (
            db.query(AccessGroup)
            .filter(
                AccessGroup.name
                == "PAYMENT_OPERATIONS"
            )
            .first()
        )

        exists = (
            db.query(AccessRevocation)
            .filter(
                AccessRevocation.employee_id
                == employee.id
            )
            .first()
        )

        if not exists:

            db.add(
                AccessRevocation(
                    employee_id=employee.id,
                    group_id=group.id,
                    reason=
                    "Unauthorized export of customer data",
                )
            )

        db.commit()

        print(
            "✅ Revocation seeded"
        )

    finally:
        db.close()


if __name__ == "__main__":
    seed_revocations()