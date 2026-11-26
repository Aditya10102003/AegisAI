from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models import (
    GroupResource
)

router = APIRouter()


@router.get("/group-resources")
def get_group_resources():

    db: Session = SessionLocal()

    try:

        data = (
            db.query(GroupResource)
            .all()
        )

        return [
            {
                "group":
                    g.group.name,

                "resource":
                    g.resource.name,
            }
            for g in data
        ]

    finally:
        db.close()