import os

import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


@pytest.fixture
def employee_token():
    response = client.post(
        "/auth/login",
        json={
            "employee_code": "employee_101",
            "password": "LabPassword101!"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


def test_employee_can_access_own_expense(
    employee_token,
    monkeypatch
):
    monkeypatch.setenv("AEGISAI_LAB_MODE", "secure")

    response = client.get(
        "/expenses/EXP-101",
        headers={
            "Authorization": f"Bearer {employee_token}"
        }
    )

    assert response.status_code == 200


def test_employee_cannot_access_other_expense(
    employee_token,
    monkeypatch
):
    monkeypatch.setenv("AEGISAI_LAB_MODE", "secure")

    response = client.get(
        "/expenses/EXP-205",
        headers={
            "Authorization": f"Bearer {employee_token}"
        }
    )

    assert response.status_code == 403


def test_vulnerable_mode_allows_bola(
    employee_token,
    monkeypatch
):
    monkeypatch.setenv("AEGISAI_LAB_MODE", "vulnerable")

    response = client.get(
        "/expenses/EXP-205",
        headers={
            "Authorization": f"Bearer {employee_token}"
        }
    )

    assert response.status_code == 200