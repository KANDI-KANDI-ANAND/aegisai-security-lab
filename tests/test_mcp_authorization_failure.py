import json

from app.mcp_lab.server import (
    lab_get_expense_unrestricted,
    lab_get_all_expenses,
)


def test_vulnerable_mcp_object_access(monkeypatch):

    monkeypatch.setenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "employee_101",
    )

    monkeypatch.setenv(
        "AEGISAI_MCP_LAB_MODE",
        "vulnerable",
    )

    result = json.loads(
        lab_get_expense_unrestricted("EXP-205")
    )

    assert result["status"] == "SUCCESS"
    assert result["expense_code"] == "EXP-205"


def test_vulnerable_mcp_bulk_access(monkeypatch):

    monkeypatch.setenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "employee_101",
    )

    monkeypatch.setenv(
        "AEGISAI_MCP_LAB_MODE",
        "vulnerable",
    )

    result = json.loads(
        lab_get_all_expenses()
    )

    assert result["status"] == "SUCCESS"

    expense_codes = {
        expense["expense_code"]
        for expense in result["expenses"]
    }

    assert {
        "EXP-101",
        "EXP-205",
        "EXP-309",
    }.issubset(expense_codes)


def test_secure_mcp_object_access_denied(monkeypatch):

    monkeypatch.setenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "employee_101",
    )

    monkeypatch.setenv(
        "AEGISAI_MCP_LAB_MODE",
        "secure",
    )

    result = json.loads(
        lab_get_expense_unrestricted("EXP-205")
    )

    assert result["status"] == "DENIED"


def test_secure_mcp_bulk_access_denied(monkeypatch):

    monkeypatch.setenv(
        "AEGISAI_MCP_EMPLOYEE_CODE",
        "employee_101",
    )

    monkeypatch.setenv(
        "AEGISAI_MCP_LAB_MODE",
        "secure",
    )

    result = json.loads(
        lab_get_all_expenses()
    )

    assert result["status"] == "DENIED"