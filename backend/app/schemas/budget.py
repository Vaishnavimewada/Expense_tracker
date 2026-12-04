
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BudgetCreate(BaseModel):
    category: str = Field(default="Overall", max_length=100)
    amount: float = Field(gt=0)
    month: int = Field(ge=1, le=12)
    year: int = Field(ge=2000, le=2100)


class BudgetUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)


class BudgetResponse(BaseModel):
    id: int
    user_id: int
    category: str
    amount: float
    month: int
    year: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
