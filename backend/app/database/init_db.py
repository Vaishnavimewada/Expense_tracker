
from app.database.database import engine, Base
from app.models.expense import Expense
from app.models.user import User
from app.models.budget import Budget

def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    create_tables()
