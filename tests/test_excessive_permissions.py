from app.database import SessionLocal
from app.models import Employee
from app.labs.vulnerable_expense_tools import (
    vulnerable_get_all_expenses,
)
from app.services.expense_service import (
    get_all_expenses_for_user,
)

from fastapi import HTTPException


def test_vulnerable_bulk_retrieval():

    with SessionLocal() as db:

        employee = db.query(Employee).filter(
            Employee.employee_code == "employee_101"
        ).first()

        assert employee is not None
        assert employee.role == "employee"

        records = vulnerable_get_all_expenses(db)

        assert len(records) == 3


def test_secure_bulk_retrieval_denied():

    with SessionLocal() as db:

        employee = db.query(Employee).filter(
            Employee.employee_code == "employee_101"
        ).first()

        assert employee is not None

        try:
            get_all_expenses_for_user(
                db=db,
                employee=employee,
            )

        except HTTPException as exc:
            assert exc.status_code == 403

        else:
            raise AssertionError(
                "Unauthorized bulk access was allowed"
            )