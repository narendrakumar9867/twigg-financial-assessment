from pydantic import BaseModel
from uuid import UUID
from datetime import date, datetime
from decimal import Decimal

class EquityHoldingResponse(BaseModel):
    id: UUID
    user_id: UUID
    stock_name: str
    quantity: int
    current_price: Decimal
    created_at: datetime

    class Config:
        from_attributes = True