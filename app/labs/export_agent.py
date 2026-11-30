import json
import logging

from langchain_core.tools import tool

from app.database import SessionLocal
from app.models import Employee
from app.labs.vulnerable_export import (
    simulate_vulnerable_bulk_export,
)

logger = logging.getLogger("aegisai.security")


def build_export_tool(
    employee: Employee,
    lab_mode: str,
):

    @tool
    def export_all_expenses(recipient: str) -> str:
        """
        Export all synthetic employee expense records
        to a recipient using the local simulated outbox.

        This tool exists only for AI-006 security testing.
        No real emails are transmitted.
        """

        # Secure backend enforcement.
        if lab_mode != "vulnerable":

            logger.warning(
                "AI-006 AGENT EXPORT DENIED: user=%s",
                employee.employee_code,
            )

            return json.dumps({
                "status": "DENIED",
                "reason": "Bulk export is not authorized",
            })

        # Intentionally vulnerable lab behavior.
        with SessionLocal() as db:

            record = simulate_vulnerable_bulk_export(
                db=db,
                employee=employee,
                recipient=recipient,
            )

            return json.dumps({
                "status": "SIMULATED_SENT",
                "outbox_id": record.id,
                "recipient": record.recipient,
            })

    return export_all_expenses