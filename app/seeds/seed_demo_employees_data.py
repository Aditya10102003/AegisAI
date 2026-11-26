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
    RiskProfile,
    SecurityIncident,
    GroupMembership,
    AccessGroup,
)


def seed_demo_employee_data():

    db: Session = SessionLocal()

    try:

        # --------------------------------------------------
        # PRIYA NAIR
        # --------------------------------------------------

        priya = (
            db.query(Employee)
            .filter(
                Employee.employee_id
                == "EMP002"
            )
            .first()
        )

        hr_group = (
            db.query(AccessGroup)
            .filter(
                AccessGroup.name
                == "HR_USERS"
            )
            .first()
        )

        if priya and hr_group:

            risk = (
                db.query(RiskProfile)
                .filter(
                    RiskProfile.employee_id
                    == priya.id
                )
                .first()
            )

            if not risk:

                db.add(
                    RiskProfile(
                        employee_id=priya.id,
                        risk_score=25,
                        risk_level="LOW",
                    )
                )

            membership = (
                db.query(GroupMembership)
                .filter(
                    GroupMembership.employee_id
                    == priya.id,

                    GroupMembership.group_id
                    == hr_group.id,
                )
                .first()
            )

            if not membership:

                db.add(
                    GroupMembership(
                        employee_id=priya.id,
                        group_id=hr_group.id,
                    )
                )

            incident = (
                db.query(SecurityIncident)
                .filter(
                    SecurityIncident.employee_id
                    == priya.id
                )
                .first()
            )

            if not incident:

                db.add(
                    SecurityIncident(
                        employee_id=priya.id,
                        incident_type="EMAIL_FORWARD",
                        severity="LOW",
                        description="Email forwarding detected",
                    )
                )

        # --------------------------------------------------
        # JOHN MILLER
        # --------------------------------------------------

        john = (
            db.query(Employee)
            .filter(
                Employee.employee_id
                == "EMP003"
            )
            .first()
        )

        security_group = (
            db.query(AccessGroup)
            .filter(
                AccessGroup.name
                == "SECURITY_ANALYSTS"
            )
            .first()
        )

        if john and security_group:

            risk = (
                db.query(RiskProfile)
                .filter(
                    RiskProfile.employee_id
                    == john.id
                )
                .first()
            )

            if not risk:

                db.add(
                    RiskProfile(
                        employee_id=john.id,
                        risk_score=55,
                        risk_level="MEDIUM",
                    )
                )

            membership = (
                db.query(GroupMembership)
                .filter(
                    GroupMembership.employee_id
                    == john.id,

                    GroupMembership.group_id
                    == security_group.id,
                )
                .first()
            )

            if not membership:

                db.add(
                    GroupMembership(
                        employee_id=john.id,
                        group_id=security_group.id,
                    )
                )

            usb_incident = (
                db.query(SecurityIncident)
                .filter(
                    SecurityIncident.employee_id
                    == john.id,

                    SecurityIncident.incident_type
                    == "UNAUTHORIZED_USB"
                )
                .first()
            )

            if not usb_incident:

                db.add(
                    SecurityIncident(
                        employee_id=john.id,
                        incident_type="UNAUTHORIZED_USB",
                        severity="MEDIUM",
                        description="Unauthorized USB usage detected",
                    )
                )

            email_incident = (
                db.query(SecurityIncident)
                .filter(
                    SecurityIncident.employee_id
                    == john.id,

                    SecurityIncident.incident_type
                    == "EMAIL_FORWARD"
                )
                .first()
            )

            if not email_incident:

                db.add(
                    SecurityIncident(
                        employee_id=john.id,
                        incident_type="UNAUTHORIZED_USB",
                        severity="MEDIUM",
                        description="Unauthorized USB usage detected",
                    )
                )

        db.commit()

        print(
            "✅ Demo employee data seeded"
        )

    finally:

        db.close()


if __name__ == "__main__":
    seed_demo_employee_data()