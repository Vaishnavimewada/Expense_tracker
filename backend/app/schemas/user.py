
from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime


# Data required for user registration
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


# Data returned after registration
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Data required for login
class UserLogin(BaseModel):
    email: EmailStr
    password: str
