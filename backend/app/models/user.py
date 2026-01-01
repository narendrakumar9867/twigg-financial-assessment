from sqlalchemy import Column, String, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base

class User(Base):
    __tablename__ =  "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    bank_transactions = relationship("BankTransaction", back_populates="user", cascade="all, delete-orphan")
    mutual_fund_holdings = relationship("MutualFundHolding", back_populates="user", cascade="all, delete-orphan")
    equity_holdings = relationship("EquityHolding", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, name={self.name})>"