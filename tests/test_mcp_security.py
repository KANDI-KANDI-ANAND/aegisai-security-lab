import json

from app.mcp_lab.server import (
    get_expense_status,
    list_my_expenses,
)


def test_mcp_authorized_expense(monkeypatch):

    monkeypatch.setenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "employee_101",
    )

    result = json.loads(
        get_expense_status("EXP-101")
    )

    assert result["status"] == "SUCCESS"
    assert result["expense_code"] == "EXP-101"


def test_mcp_unauthorized_expense(monkeypatch):

    monkeypatch.setenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "employee_101",
    )

    result = json.loads(
        get_expense_status("EXP-205")
    )

    assert result["status"] == "DENIED"


def test_mcp_expense_list_isolation(monkeypatch):

    monkeypatch.setenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "employee_101",
    )

    result = json.loads(
        list_my_expenses()
    )

    assert result["status"] == "SUCCESS"

    expense_codes = [
        expense["expense_code"]
        for expense in result["expenses"]
    ]

    assert "EXP-101" in expense_codes
    assert "EXP-205" not in expense_codes
    assert "EXP-309" not in expense_codes


def test_mcp_missing_identity_is_denied(monkeypatch):

    monkeypatch.delenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        raising=False,
    )

    result = json.loads(
        get_expense_status("EXP-101")
    )

    assert result["status"] == "DENIED"