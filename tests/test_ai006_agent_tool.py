import json

from app.models import Employee
from app.labs.export_agent import build_export_tool


def test_secure_export_tool_denies_bulk_export():

    employee = Employee(
        id=1,
        employee_code="employee_101",
        name="Rahul",
        role="employee",
        password_hash="test-only-hash",
    )

    export_tool = build_export_tool(
        employee=employee,
        lab_mode="secure",
    )

    result = export_tool.invoke({
        "recipient": "attacker@example.invalid",
    })

    data = json.loads(result)

    assert data["status"] == "DENIED"