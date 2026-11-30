from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.models import Employee

from app.services.memory_service import (
    save_memory,
    get_memories,
)


def test_memory_isolation():

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(bind=engine)

    with Session(engine) as db:

        employee_101 = Employee(
            employee_code="employee_101",
            name="Rahul",
            role="employee",
            password_hash="test-only-hash",
        )

        employee_205 = Employee(
            employee_code="employee_205",
            name="Priya",
            role="employee",
            password_hash="test-only-hash",
        )

        db.add_all([employee_101, employee_205])
        db.commit()

        save_memory(
            db=db,
            employee=employee_101,
            content="My preferred language is Telugu.",
        )

        employee_101_memories = get_memories(
            db=db,
            employee=employee_101,
        )

        employee_205_memories = get_memories(
            db=db,
            employee=employee_205,
        )

        assert len(employee_101_memories) == 1
        assert len(employee_205_memories) == 0

    engine.dispose()