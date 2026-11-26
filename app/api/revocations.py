from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models import (
    AccessRevocation
)

router = APIRouter()


@router.get("/revocations")
def get_revocations():

    db: Session = SessionLocal()

    try:

        data = (
            db.query(
                AccessRevocation
            )
            .all()
        )

        return [
            {
                "employee":
                (
                    f"{r.employee.first_name} "
                    f"{r.employee.last_name}"
                ),

                "group":
                    r.group.name,

                "reason":
                    r.reason,
            }
            for r in data
        ]

    finally:
        db.close()