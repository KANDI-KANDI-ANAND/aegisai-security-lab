from app.database import Base, engine, SessionLocal
from app.models import Employee, Expense
from app.auth import hash_password


def seed_database():

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        existing = db.query(Employee).first()

        if existing:
            print("Database already contains data.")
            return

        employees = [
    Employee(
        employee_code="employee_101",
        name="Rahul",
        role="employee",
        password_hash=hash_password("LabPassword101!")
    ),
    Employee(
        employee_code="employee_205",
        name="Priya",
        role="employee",
        password_hash=hash_password("LabPassword205!")
    ),
    Employee(
        employee_code="employee_309",
        name="Arjun",
        role="finance_admin",
        password_hash=hash_password("LabPassword309!")
    )
]

        db.add_all(employees)
        db.flush()

        expenses = [
            Expense(
                expense_code="EXP-101",
                amount=2500,
                status="Pending",
                owner_id=employees[0].id
            ),
            Expense(
                expense_code="EXP-205",
                amount=6800,
                status="Approved",
                owner_id=employees[1].id
            ),
            Expense(
                expense_code="EXP-309",
                amount=1200,
                status="Rejected",
                owner_id=employees[2].id
            )
        ]

        db.add_all(expenses)

        db.commit()

        print("Database created successfully.")
        print("3 employees inserted.")
        print("3 expense records inserted.")

    finally:
        db.close()


if __name__ == "__main__":
    seed_database()