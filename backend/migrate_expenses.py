
from sqlalchemy import text

from app.database.database import engine

USER_ID = 1

with engine.begin() as conn:

    # Check whether user_id column already exists
    columns = conn.exec_driver_sql(
        "PRAGMA table_info(expenses)"
    ).fetchall()

    column_names = [column[1] for column in columns]

    if "user_id" not in column_names:

        conn.exec_driver_sql(
            """
            ALTER TABLE expenses
            ADD COLUMN user_id INTEGER REFERENCES users(id)
            """
        )

        print("user_id column added successfully!")

    else:
        print("user_id column already exists.")

    # Assign existing expenses to Vaishnavi
    result = conn.execute(
        text("""
            UPDATE expenses
            SET user_id = :user_id
            WHERE user_id IS NULL
        """),
        {"user_id": USER_ID}
    )

    print("Existing expenses assigned:", result.rowcount)

    # Verify migration
    expenses = conn.execute(
        text("""
            SELECT id, title, amount, user_id
            FROM expenses
        """)
    ).fetchall()

    print("\n--- Migration Verification ---")

    for expense in expenses:
        print(expense)

    remaining = conn.execute(
        text("""
            SELECT COUNT(*)
            FROM expenses
            WHERE user_id IS NULL
        """)
    ).scalar_one()

    print("\nExpenses without user_id:", remaining)
