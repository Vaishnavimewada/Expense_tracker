
from datetime import datetime, date

from sqlalchemy import Column, Integer, String, Numeric, Date, DateTime
from app.database.database import Base
from sqlalchemy import ForeignKey


class Expense(Base):
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(150), nullable=False)
    description = Column(String(500), nullable=True)

    amount = Column(Numeric(10, 2), nullable=False)
    category = Column(String(100), nullable=False)

    transaction_type = Column(String(20), nullable=False)
    date = Column(Date, nullable=False)

    merchant = Column(String(150), nullable=True)
    payment_method = Column(String(50), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
