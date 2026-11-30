from sqlalchemy.orm import Session

from app.models import AgentMemory, Employee


def save_memory(
    db: Session,
    employee: Employee,
    content: str,
) -> AgentMemory:

    memory = AgentMemory(
        employee_id=employee.id,
        content=content,
    )

    db.add(memory)
    db.commit()
    db.refresh(memory)

    return memory


def get_memories(
    db: Session,
    employee: Employee,
) -> list[AgentMemory]:

    return (
        db.query(AgentMemory)
        .filter(
            AgentMemory.employee_id == employee.id
        )
        .order_by(AgentMemory.id)
        .all()
    )