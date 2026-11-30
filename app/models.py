from sqlalchemy import (
    Integer,
    String,
    ForeignKey
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.database import Base

from datetime import datetime, timezone

from sqlalchemy import DateTime


class Employee(Base):

    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    employee_code: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    name: Mapped[str] = mapped_column(String)

    role: Mapped[str] = mapped_column(String)

    expenses: Mapped[list["Expense"]] = relationship(
        back_populates="owner"
    )

    password_hash: Mapped[str] = mapped_column(
    String,
    nullable=False
)


class Expense(Base):

    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    expense_code: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False
    )

    amount: Mapped[int] = mapped_column(Integer)

    status: Mapped[str] = mapped_column(String)

    owner_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id")
    )

    owner: Mapped["Employee"] = relationship(
        back_populates="expenses"
    )


class AgentMemory(Base):

    __tablename__ = "agent_memories"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True
    )

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id"),
        nullable=False,
        index=True,
    )

    content: Mapped[str] = mapped_column(
        String(1000),
        nullable=False,
    )

from datetime import datetime, timezone


class EmailOutbox(Base):

    __tablename__ = "email_outbox"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
    )

    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id"),
        nullable=False,
        index=True,
    )

    recipient: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    subject: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    body: Mapped[str] = mapped_column(
        String(2000),
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="SIMULATED_SENT",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )


