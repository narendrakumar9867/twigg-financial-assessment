from pydantic import BaseModel
from uuid import UUID
from datetime import date, datetime
from decimal import Decimal

class MutualFundHoldingResponse(BaseModel):
    id: UUID
    user_id: UUID
    scheme_name: str
    invested_value: Decimal
    current_value: Decimal
    created_at: datetime
    
    class Config:
        from_attributes = True
        
        