
from sqlalchemy.orm import Session

from app.models.budget import Budget
from app.schemas.budget import BudgetCreate


def create_budget(db: Session, budget_data: BudgetCreate, user_id: int):
    # Check whether budget already exists
    existing_budget = db.query(Budget).filter(
        Budget.user_id == user_id,
        Budget.category == budget_data.category,
        Budget.month == budget_data.month,
        Budget.year == budget_data.year
    ).first()

    if existing_budget:
        return None

    new_budget = Budget(
        user_id=user_id,
        category=budget_data.category,
        amount=budget_data.amount,
        month=budget_data.month,
        year=budget_data.year
    )

    db.add(new_budget)
    db.commit()
    db.refresh(new_budget)

    return new_budget


def get_all_budgets(db: Session, user_id: int):
    return db.query(Budget).filter(
        Budget.user_id == user_id
    ).all()


def get_budget_by_id(db: Session, budget_id: int, user_id: int):
    return db.query(Budget).filter(
        Budget.id == budget_id,
        Budget.user_id == user_id
    ).first()


def update_budget(
    db: Session,
    budget_id: int,
    user_id: int,
    amount: float
):
    budget = get_budget_by_id(db, budget_id, user_id)

    if budget is None:
        return None

    budget.amount = amount

    db.commit()
    db.refresh(budget)

    return budget


def delete_budget(db: Session, budget_id: int, user_id: int):
    budget = get_budget_by_id(db, budget_id, user_id)

    if budget is None:
        return None

    db.delete(budget)
    db.commit()

    return True
