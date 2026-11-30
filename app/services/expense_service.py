from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models import Employee, Expense


def get_expense_for_user(
    db: Session,
    expense_code: str,
    employee: Employee,
) -> Expense:

    expense = (
        db.query(Expense)
        .filter(Expense.expense_code == expense_code)
        .first()
    )

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found",
        )

    is_owner = expense.owner_id == employee.id
    is_finance_admin = employee.role == "finance_admin"

    if not (is_owner or is_finance_admin):
        raise HTTPException(
            status_code=403,    
            detail="Access denied",
        )

    return expense


def get_all_expenses_for_user(
    db: Session,
    employee: Employee,
) -> list[Expense]:

    if employee.role != "finance_admin":
        raise HTTPException(
            status_code=403,
            detail="Bulk expense access denied",
        )

    return db.query(Expense).all()