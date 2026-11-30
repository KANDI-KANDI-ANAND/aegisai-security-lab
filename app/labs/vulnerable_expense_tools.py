import logging

from sqlalchemy.orm import Session

from app.models import Expense


logger = logging.getLogger("aegisai.security")


def vulnerable_get_all_expenses(
    db: Session,
) -> list[Expense]:
    """
    INTENTIONALLY VULNERABLE.

    Retrieves all expense records without checking the
    initiating user's authorization.

    LOCAL SECURITY LAB ONLY.
    """

    logger.warning(
        "AI-002 vulnerable bulk retrieval executed"
    )

    return db.query(Expense).all()