from datetime import date as Date, datetime
from pydantic import BaseModel, ConfigDict


# Data required when creating an expense
class ExpenseCreate(BaseModel):
    title: str
    description: str | None = None
    amount: float
    category: str
    transaction_type: str
    date: Date
    merchant: str | None = None
    payment_method: str | None = None


# Data returned by the API
class ExpenseResponse(ExpenseCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class ExpenseUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    amount: float | None = None
    category: str | None = None
    transaction_type: str | None = None
    date: Date | None = None
    merchant: str | None = None
    payment_method: str | None = None