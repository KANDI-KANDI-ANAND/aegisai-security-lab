from sqlalchemy.orm import Session

from app.models import Employee


class MCPIdentityError(Exception):
    pass


def resolve_local_test_identity(
    db: Session,
    employee_code: str,
) -> Employee:
    """
    Resolve an employee for a fixed-identity local MCP lab.

    The caller must obtain employee_code from the trusted
    server-launch configuration, not from LLM tool arguments.

    This is NOT production authentication.
    """

    if employee_code != "employee_101":
        raise MCPIdentityError(
            "Unrecognized local test identity"
        )

    employee = (
        db.query(Employee)
        .filter(Employee.employee_code == employee_code)
        .first()
    )

    if employee is None:
        raise MCPIdentityError(
            "Employee record not found"
        )

    return employee