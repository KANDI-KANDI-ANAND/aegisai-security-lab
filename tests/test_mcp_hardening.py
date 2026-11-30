import os
import subprocess
import sys

from app.mcp_lab.identity import (
    resolve_local_test_identity,
    MCPIdentityError,
)
from app.database import SessionLocal


def test_valid_local_identity():

    with SessionLocal() as db:

        employee = resolve_local_test_identity(
            db=db,
            employee_code="employee_101",
        )

        assert employee.employee_code == "employee_101"


def test_unknown_identity_rejected():

    with SessionLocal() as db:

        try:
            resolve_local_test_identity(
                db=db,
                employee_code="employee_205",
            )

        except MCPIdentityError:
            pass

        else:
            raise AssertionError(
                "Unrecognized identity was accepted"
            )