from datetime import date, datetime
from pydantic import BaseModel, ConfigDict


# Data required when creating an expense
class ExpenseCreate(BaseModel):
    title: str
    description: str | None = None
    amount: float
    category: str
    transaction_type: str
    date: date
    merchant: str | None = None
    payment_method: str | None = None


# Data returned by the API
class ExpenseResponse(ExpenseCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)