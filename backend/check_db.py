
from app.database.database import SessionLocal, engine
from app.models.user import User

db = SessionLocal()

try:
    users = db.query(User).all()

    print("\n--- Registered Users ---")

    for user in users:
        print(
            f"ID: {user.id}, "
            f"Name: {user.name}, "
            f"Email: {user.email}"
        )

finally:
    db.close()


# Check existing database structure without ORM
with engine.connect() as conn:

    columns = conn.exec_driver_sql(
        "PRAGMA table_info(expenses)"
    ).fetchall()

    expense_count = conn.exec_driver_sql(
        "SELECT COUNT(*) FROM expenses"
    ).scalar()

    print("\n--- Existing Expense Table ---")
    print("Total expenses:", expense_count)

    print("\nExisting columns:")
    for column in columns:
        print(column[1])
