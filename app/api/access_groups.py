from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.core.database import SessionLocal

from app.models import AccessGroup

router = APIRouter()


@router.get("/access-groups")
def get_access_groups():

    db: Session = SessionLocal()

    try:

        groups = (
            db.query(AccessGroup)
            .all()
        )

        return [
            {
                "id": g.id,
                "name": g.name,
                "description":
                    g.description,
            }
            for g in groups
        ]

    finally:
        db.close()