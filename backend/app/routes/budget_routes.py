from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.user import User
from app.core.dependencies import get_current_user
from app.schemas.budget import (
    BudgetCreate,
    BudgetUpdate,
    BudgetResponse
)
from app.services.budget_service import (
    create_budget,
    get_all_budgets,
    get_budget_by_id,
    update_budget,
    delete_budget
)

router = APIRouter(
    prefix="/budgets",
    tags=["Budget Management"]
)


@router.post("/", response_model=BudgetResponse, status_code=201)
def add_budget(
    budget_data: BudgetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    budget = create_budget(db, budget_data, current_user.id)

    if budget is None:
        raise HTTPException(
            status_code=409,
            detail="Budget already exists for this category and month"
        )

    return budget


@router.get("/", response_model=list[BudgetResponse])
def list_budgets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_budgets(db, current_user.id)


@router.get("/{budget_id}", response_model=BudgetResponse)
def get_budget(
    budget_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    budget = get_budget_by_id(db, budget_id, current_user.id)

    if budget is None:
        raise HTTPException(status_code=404, detail="Budget not found")

    return budget


@router.put("/{budget_id}", response_model=BudgetResponse)
def edit_budget(
    budget_id: int,
    budget_data: BudgetUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if budget_data.amount is None:
        raise HTTPException(
            status_code=422,
            detail="Budget amount is required"
        )

    budget = update_budget(
        db,
        budget_id,
        current_user.id,
        budget_data.amount
    )

    if budget is None:
        raise HTTPException(status_code=404, detail="Budget not found")

    return budget


@router.delete("/{budget_id}")
def remove_budget(
    budget_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    result = delete_budget(db, budget_id, current_user.id)

    if result is None:
        raise HTTPException(status_code=404, detail="Budget not found")

    return {
        "message": "Budget deleted successfully",
        "budget_id": budget_id
    }