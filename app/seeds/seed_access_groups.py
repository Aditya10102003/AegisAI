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

from app.models import (
    AccessGroup,
    Employee,
    GroupMembership,
)

from sqlalchemy.orm import Session

from app.core.database import SessionLocal


def seed_access_groups():
    db: Session = SessionLocal()

    groups = [
        (
            "JAVA_DEVELOPERS",
            "Java development team",
        ),
        (
            "PAYMENT_OPERATIONS",
            "Payment processing users",
        ),
        (
            "HR_USERS",
            "Human resources users",
        ),
        (
            "SECURITY_ANALYSTS",
            "Security operations analysts",
        ),
    ]

    try:
        for name, description in groups:

            exists = (
                db.query(AccessGroup)
                .filter(
                    AccessGroup.name == name
                )
                .first()
            )

            if not exists:

                db.add(
                    AccessGroup(
                        name=name,
                        description=description,
                    )
                )
        rahul = (
            db.query(Employee)
            .filter(
                Employee.employee_id == "EMP001"
            )
            .first()
        )

        priya = (
            db.query(Employee)
            .filter(
                Employee.employee_id == "EMP002"
            )
            .first()
        )

        john = (
            db.query(Employee)
            .filter(
                Employee.employee_id == "EMP003"
            )
            .first()
        )

        java_group = (
            db.query(AccessGroup)
            .filter(
                AccessGroup.name ==
                "JAVA_DEVELOPERS"
            )
            .first()
        )

        hr_group = (
            db.query(AccessGroup)
            .filter(
                AccessGroup.name ==
                "HR_USERS"
            )
            .first()
        )

        security_group = (
            db.query(AccessGroup)
            .filter(
                AccessGroup.name ==
                "SECURITY_ANALYSTS"
            )
            .first()
        )

        memberships = [
            (rahul, java_group),
            (priya, hr_group),
            (john, security_group),
        ]

        for employee, group in memberships:

            exists = (
                db.query(GroupMembership)
                .filter(
                    GroupMembership.employee_id
                    == employee.id,

                    GroupMembership.group_id
                    == group.id,
                )
                .first()
            )

            if not exists:
                db.add(
                    GroupMembership(
                        employee_id=employee.id,
                        group_id=group.id,
                    )
                )

        db.commit()

        print(
            "✅ Access Groups seeded"
        )       

    finally:
        db.close()


if __name__ == "__main__":
    seed_access_groups()