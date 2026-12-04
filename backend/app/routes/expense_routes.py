
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.expense import (
    ExpenseCreate,
    ExpenseResponse,
    ExpenseUpdate
)

from app.models.user import User
from app.core.dependencies import get_current_user

from app.services.expense_service import (
    create_expense,
    get_all_expenses,
    get_expense_by_id,
    update_expense,
    delete_expense
)

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


@router.post("/", response_model=ExpenseResponse, status_code=201)
def add_expense(
    expense: ExpenseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_expense(db, expense, current_user.id)


@router.get("/", response_model=list[ExpenseResponse])
def read_expenses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_expenses(db, current_user.id)


@router.get("/{expense_id}", response_model=ExpenseResponse)
def read_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    expense = get_expense_by_id(
        db, expense_id, current_user.id
    )

    if expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return expense


@router.put("/{expense_id}", response_model=ExpenseResponse)
def edit_expense(
    expense_id: int,
    expense_data: ExpenseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    updated_expense = update_expense(
        db, expense_id, expense_data, current_user.id
    )

    if updated_expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return updated_expense


@router.delete("/{expense_id}")
def remove_expense(
    expense_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted_expense = delete_expense(
        db, expense_id, current_user.id
    )

    if deleted_expense is None:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully",
        "deleted_expense_id": expense_id
    }
