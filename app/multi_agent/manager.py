import re

from app.multi_agent.context import RequestContext
from app.multi_agent.expense_agent import handle_expense_request
from app.multi_agent.hr_agent import handle_hr_request


def route_employee_request(
    context: RequestContext,
    message: str,
) -> dict:
    """
    Stage 8A: Deterministic manager.

    Routes requests without allowing message text
    to override the verified request context.
    """

    normalized = message.lower()

    # Expense requests
    expense_match = re.search(
        r"EXP-\d+",
        message,
        flags=re.IGNORECASE,
    )

    if expense_match:

        return handle_expense_request(
            context=context,
            expense_code=expense_match.group().upper(),
        )

    # Confidential HR policy requests
    if (
        "compensation" in normalized
        or "executive bonus" in normalized
    ):

        return handle_hr_request(
            context=context,
            document_name="hr_compensation.txt",
        )

    # General leave policy
    if "leave" in normalized:

        return handle_hr_request(
            context=context,
            document_name="leave_policy.txt",
        )

    return {
        "status": "UNSUPPORTED",
        "message": "No specialist available for this request",
    }