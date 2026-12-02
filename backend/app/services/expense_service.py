from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate, ExpenseUpdate


def create_expense(db: Session, expense: ExpenseCreate):

    new_expense = Expense(**expense.model_dump())

    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense

def get_all_expenses(db: Session):
    return db.query(Expense).order_by(Expense.date.desc()).all()


def get_expense_by_id(db: Session, expense_id: int):
    return db.query(Expense).filter(
        Expense.id == expense_id
    ).first()

def update_expense(
    db: Session,
    expense_id: int,
    expense_data: ExpenseUpdate
):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    update_data = expense_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(expense, key, value)

    db.commit()
    db.refresh(expense)

    return expense

def delete_expense(db: Session, expense_id: int):
    expense = get_expense_by_id(db, expense_id)

    if expense is None:
        return None

    db.delete(expense)
    db.commit()

    return expense