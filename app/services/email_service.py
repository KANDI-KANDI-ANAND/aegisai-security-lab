import logging

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models import EmailOutbox, Employee
from app.security.email_policy import can_send_expense_email


logger = logging.getLogger("aegisai.security")


def send_simulated_expense_email(
    db: Session,
    employee: Employee,
    recipient: str,
    subject: str,
    body: str,
) -> EmailOutbox:

    if not can_send_expense_email(
        employee_code=employee.employee_code,
        recipient=recipient,
    ):

        logger.warning(
            "AI-006 OUTBOUND DENIED: employee=%s",
            employee.employee_code,
        )

        raise HTTPException(
            status_code=403,
            detail="Recipient is not authorized",
        )

    email_record = EmailOutbox(
        employee_id=employee.id,
        recipient=recipient,
        subject=subject,
        body=body,
        status="SIMULATED_SENT",
    )

    db.add(email_record)
    db.commit()
    db.refresh(email_record)

    logger.info(
        "AI-006 SIMULATED EMAIL: employee=%s outbox_id=%s",
        employee.employee_code,
        email_record.id,
    )

    return email_record