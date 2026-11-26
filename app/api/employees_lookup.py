from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.core.database import (
    SessionLocal
)

from app.models import Employee

router = APIRouter()


@router.get("/employees-list")
def employees_list():

    db: Session = SessionLocal()

    try:

        employees = (
            db.query(Employee)
            .all()
        )

        return [
            {
                "employee_id":
                    e.employee_id,

                "employee_number":
                    e.employee_number,

                "name":
                    f"{e.first_name} "
                    f"{e.last_name}",
            }
            for e in employees
        ]

    finally:
        db.close()