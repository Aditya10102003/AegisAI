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
    AccessGroup,
    Resource,
    GroupResource,
)

def seed_group_resources():

    db: Session = SessionLocal()

    try:

        mappings = [
            (
                "JAVA_DEVELOPERS",
                "finance-dashboard",
            ),
            (
                "JAVA_DEVELOPERS",
                "payment-api",
            ),
            (
                "HR_USERS",
                "hr-portal",
            ),
            (
                "SECURITY_ANALYSTS",
                "security-console",
            ),
        ]

        for group_name, resource_identifier in mappings:

            group = (
                db.query(AccessGroup)
                .filter(
                    AccessGroup.name
                    == group_name
                )
                .first()
            )

            resource = (
                db.query(Resource)
                .filter(
                    Resource.resource_identifier
                    == resource_identifier
                )
                .first()
            )

            exists = (
                db.query(GroupResource)
                .filter(
                    GroupResource.group_id
                    == group.id,

                    GroupResource.resource_id
                    == resource.id,
                )
                .first()
            )

            if not exists:

                db.add(
                    GroupResource(
                        group_id=group.id,
                        resource_id=resource.id,
                    )
                )

        db.commit()

        print(
            "✅ Group Resources Seeded"
        )

    finally:
        db.close()


if __name__ == "__main__":
    seed_group_resources()