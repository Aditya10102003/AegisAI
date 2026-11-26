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

from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models import (
    Employee,
    AccessGroup,
    AccessUsage,
    AccessExtension,
)
def seed_usage():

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
                == "JAVA_DEVELOPERS"
            )
            .first()
        )

        usage = AccessUsage(
            employee_id=employee.id,
            group_id=group.id,
            last_used=
                datetime.utcnow()
                - timedelta(days=120),
            access_count=2,
        )

        db.add(usage)

        extension = AccessExtension(
            employee_id=employee.id,
            group_id=group.id,
            expiry_date=
                datetime.utcnow()
                + timedelta(days=15),
            business_reason=
                "Need access for project work",
        )

        db.add(extension)

        db.commit()

        print(
            "✅ Usage seeded"
        )

    finally:
        db.close()


if __name__ == "__main__":
    seed_usage()