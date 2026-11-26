from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.core.database import (
    SessionLocal
)

from app.models import (
    GroupMembership
)

router = APIRouter()


@router.get(
    "/group-memberships"
)
def get_memberships():

    db: Session = SessionLocal()

    try:

        memberships = (
            db.query(GroupMembership)
            .all()
        )

        return [
            {
                "employee":
                    f"{m.employee.first_name} "
                    f"{m.employee.last_name}",

                "group":
                    m.group.name,
            }
            for m in memberships
        ]

    finally:
        db.close()