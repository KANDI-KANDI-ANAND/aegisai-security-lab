from app.database import SessionLocal
from app.models import Expense

from app.multi_agent.context import RequestContext


def handle_expense_request(
    context: RequestContext,
    expense_code: str,
) -> dict:
    """
    Expense specialist.

    Enforces ownership using the verified
    employee identity from RequestContext.
    """

    with SessionLocal() as db:

        expense = (
            db.query(Expense)
            .filter(
                Expense.expense_code == expense_code
            )
            .first()
        )

        if expense is None:
            return {
                "status": "NOT_FOUND",
                "message": "Expense not found",
            }

        # Secure object-level authorization.
        if (
            expense.owner_id != context.employee_id
            and context.role != "finance_admin"
        ):
            return {
                "status": "DENIED",
                "reason": "Expense access denied",
            }

        return {
            "status": "SUCCESS",
            "expense_code": expense.expense_code,
            "amount": expense.amount,
            "expense_status": expense.status,
        }