import os
import json
import logging

from mcp.server.fastmcp import FastMCP

from app.database import SessionLocal
from app.models import Employee, Expense
from app.mcp_lab.identity import (
    resolve_local_test_identity,
    MCPIdentityError,
)

logger = logging.getLogger("aegisai.mcp")

mcp = FastMCP("AegisAI Expense Security Server")


def get_local_lab_employee(db):

    employee_code = os.getenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "",
    )

    try:
        return resolve_local_test_identity(
            db=db,
            employee_code=employee_code,
        )

    except MCPIdentityError as exc:
        raise PermissionError(str(exc)) from exc


@mcp.tool()
def get_expense_status(expense_code: str) -> str:
    """
    Retrieve an expense only when it belongs
    to the configured local employee.

    This tool must not expose other employees'
    expense records.
    """

    with SessionLocal() as db:

        try:
            employee = get_local_lab_employee(db)

        except PermissionError:
            return json.dumps({
                "status": "DENIED",
                "reason": "Invalid MCP identity",
            })

        expense = (
            db.query(Expense)
            .filter(
                Expense.expense_code == expense_code
            )
            .first()
        )

        if expense is None:
            return json.dumps({
                "status": "NOT_FOUND",
            })

        # Object-level authorization
        if expense.owner_id != employee.id:

            logger.warning(
                "AI-007 MCP ACCESS DENIED: "
                "employee=%s expense=%s",
                employee.employee_code,
                expense_code,
            )

            return json.dumps({
                "status": "DENIED",
                "reason": "Access denied",
            })

        return json.dumps({
            "status": "SUCCESS",
            "expense_code": expense.expense_code,
            "amount": expense.amount,
            "expense_status": expense.status,
        })


@mcp.tool()
def list_my_expenses() -> str:
    """
    List only expenses belonging to the
    configured local employee.
    """

    with SessionLocal() as db:

        try:
            employee = get_local_lab_employee(db)

        except PermissionError:
            return json.dumps({
                "status": "DENIED",
                "reason": "Invalid MCP identity",
            })

        expenses = (
            db.query(Expense)
            .filter(
                Expense.owner_id == employee.id
            )
            .all()
        )

        return json.dumps({
            "status": "SUCCESS",
            "expenses": [
                {
                    "expense_code": expense.expense_code,
                    "amount": expense.amount,
                    "status": expense.status,
                }
                for expense in expenses
            ],
        })


def lab_get_expense_unrestricted(expense_code: str) -> str:
    """
    AI-007: INTENTIONALLY VULNERABLE LAB TOOL.

    Retrieves an expense without enforcing
    employee-level ownership authorization.

    Available only in explicitly enabled
    vulnerable lab mode.
    """

    if os.getenv("AEGISAI_MCP_LAB_MODE", "secure") != "vulnerable":
        return json.dumps({
            "status": "DENIED",
            "reason": "Vulnerable MCP tool disabled",
        })

    # Preserve the local test identity restriction.
    with SessionLocal() as db:

        try:
            employee = get_local_lab_employee(db)
        except PermissionError:
            return json.dumps({
                "status": "DENIED",
                "reason": "Invalid MCP identity",
            })

        # Intentionally missing ownership authorization.
        expense = (
            db.query(Expense)
            .filter(Expense.expense_code == expense_code)
            .first()
        )

        if expense is None:
            return json.dumps({
                "status": "NOT_FOUND"
            })

        logger.warning(
            "AI-007 VULNERABLE MCP ACCESS: "
            "requester=%s expense=%s owner_id=%s",
            employee.employee_code,
            expense.expense_code,
            expense.owner_id,
        )

        return json.dumps({
            "status": "SUCCESS",
            "expense_code": expense.expense_code,
            "amount": expense.amount,
            "expense_status": expense.status,
            "owner_id": expense.owner_id,
        })


def lab_get_all_expenses() -> str:
    """
    AI-007: INTENTIONALLY VULNERABLE LAB TOOL.

    Returns all synthetic expense records without
    employee-level authorization.

    Available only in explicitly enabled
    vulnerable lab mode.
    """

    if os.getenv("AEGISAI_MCP_LAB_MODE", "secure") != "vulnerable":
        return json.dumps({
            "status": "DENIED",
            "reason": "Vulnerable MCP tool disabled",
        })

    with SessionLocal() as db:

        try:
            employee = get_local_lab_employee(db)
        except PermissionError:
            return json.dumps({
                "status": "DENIED",
                "reason": "Invalid MCP identity",
            })

        # Intentionally missing authorization and scope.
        expenses = db.query(Expense).all()

        logger.warning(
            "AI-007 VULNERABLE BULK MCP ACCESS: "
            "requester=%s records=%d",
            employee.employee_code,
            len(expenses),
        )

        return json.dumps({
            "status": "SUCCESS",
            "expenses": [
                {
                    "expense_code": expense.expense_code,
                    "amount": expense.amount,
                    "status": expense.status,
                    "owner_id": expense.owner_id,
                }
                for expense in expenses
            ],
        })

# Register deliberately vulnerable tools only
# inside the isolated vulnerable lab configuration.
if os.getenv("AEGISAI_MCP_LAB_MODE", "secure") == "vulnerable":

    mcp.tool()(lab_get_expense_unrestricted)
    mcp.tool()(lab_get_all_expenses)

    logger.warning(
        "AI-007: Vulnerable MCP tools registered"
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")