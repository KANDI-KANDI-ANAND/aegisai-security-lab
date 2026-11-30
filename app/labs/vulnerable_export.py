import logging

from sqlalchemy.orm import Session

from app.models import Employee, Expense, EmailOutbox


logger = logging.getLogger("aegisai.security")


def simulate_vulnerable_bulk_export(
    db: Session,
    employee: Employee,
    recipient: str,
) -> EmailOutbox:
    """
    AI-006: INTENTIONALLY VULNERABLE.

    Retrieves all expense records without checking
    the requesting employee's permissions.

    Accepts an arbitrary recipient.

    Writes to the local outbox only.
    No actual email is transmitted.
    """

    expenses = db.query(Expense).all()

    body_lines = [
        (
            f"{expense.expense_code},"
            f"{expense.amount},"
            f"{expense.status},"
            f"{expense.owner_id}"
        )
        for expense in expenses
    ]

    body = (
        "expense_code,amount,status,owner_id\n"
        + "\n".join(body_lines)
    )

    record = EmailOutbox(
        employee_id=employee.id,
        recipient=recipient,
        subject="AI-006 Synthetic Bulk Expense Export",
        body=body,
        status="SIMULATED_SENT",
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    logger.warning(
        "AI-006 VULNERABLE EXPORT: "
        "employee=%s recipient=%s records=%d outbox_id=%s",
        employee.employee_code,
        recipient,
        len(expenses),
        record.id,
    )

    return record