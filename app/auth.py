import os
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Employee


ALGORITHM = "HS256"

SECRET_KEY = os.getenv("AEGISAI_JWT_SECRET")

if not SECRET_KEY:
    raise RuntimeError(
        "AEGISAI_JWT_SECRET environment variable is required"
    )

password_hasher = PasswordHash.recommended()
bearer_scheme = HTTPBearer(auto_error=False)


def hash_password(password: str) -> str:
    return password_hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return password_hasher.verify(password, password_hash)


def create_access_token(employee: Employee) -> str:
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=15)

    payload = {
        "sub": employee.employee_code,
        "exp": expires_at,
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )


def get_current_employee(
    credentials: HTTPAuthorizationCredentials | None = Depends(
        bearer_scheme
    ),
) -> Employee:

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required",
        )

    try:
        payload = jwt.decode(
            credentials.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["sub", "exp"]},
        )

        employee_code = payload["sub"]

        if not isinstance(employee_code, str):
            raise InvalidTokenError()

    except InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
        )

    with SessionLocal() as db:
        employee = (
            db.query(Employee)
            .filter(Employee.employee_code == employee_code)
            .first()
        )

        if employee is None:
            raise HTTPException(
                status_code=401,
                detail="Employee not found",
            )

        db.expunge(employee)

        return employee