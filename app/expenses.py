import os

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.auth import get_current_employee
from app.database import SessionLocal
from app.models import Employee, Expense


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


class ExpenseResponse(BaseModel):
    expense_code: str
    amount: int
    status: str
    owner: str


def is_vulnerable_mode() -> bool:
    return os.getenv("AEGISAI_LAB_MODE", "secure").lower() == "vulnerable"


@router.get("/{expense_code}", response_model=ExpenseResponse)
def get_expense(
    expense_code: str,
    employee: Employee = Depends(get_current_employee),
):

    with SessionLocal() as db:

        expense = (
            db.query(Expense)
            .filter(Expense.expense_code == expense_code)
            .first()
        )

        if expense is None:
            raise HTTPException(
                status_code=404,
                detail="Expense not found"
            )

        # INTENTIONALLY VULNERABLE LAB CONFIGURATION
        # Skips object-level authorization.
        if is_vulnerable_mode():
            print(
                "[LAB WARNING] BOLA authorization check bypassed"
            )

        else:
            # SECURE CONFIGURATION
            is_owner = expense.owner_id == employee.id

            is_finance_admin = employee.role == "finance_admin"

            if not (is_owner or is_finance_admin):
                raise HTTPException(
                    status_code=403,
                    detail="Access denied"
                )

        return ExpenseResponse(
            expense_code=expense.expense_code,
            amount=expense.amount,
            status=expense.status,
            owner=expense.owner.employee_code
        )