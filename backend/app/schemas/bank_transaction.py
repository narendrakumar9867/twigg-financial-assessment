from pydantic import BaseModel
from uuid import UUID
from datetime import date, datetime
from decimal import Decimal

class BankTransactionResponse(BaseModel):
    id: UUID
    user_id: UUID
    amount: Decimal
    category: str
    merchant: str
    transaction_date: date
    created_at: datetime
    
    class Config:
        from_attributes = True