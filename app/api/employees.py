from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models import Employee

router = APIRouter()

@router.get("/employees")
def get_employees(db: Session = Depends(get_db)):
    """
    Retrieve all employees with their basic information.

    Returns:
        List of employees with employee_id, first_name, last_name, and email.
    """
    employees = db.query(Employee).all()
    return [
        {
                
            "employee_id": employee.employee_id,
            "employee_number": employee.employee_number,
            "full_name": f"{employee.first_name} {employee.last_name}",
            "department": employee.department.name,
            "role": "Employee",
            "email": employee.email,
        }
        for employee in employees
    ]