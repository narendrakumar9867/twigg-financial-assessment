from sqlalchemy import Column, String, Numeric, Date, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base

class MutualFundHolding(Base):
    __tablename__ = "mutual_fund_holdings"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    scheme_name = Column(String, nullable=False)
    invested_value = Column(Numeric(12, 2), nullable=False)
    current_value = Column(Numeric(12,2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User", back_populates="mutual_fund_holdings")
    
    __table_args__ = (
        CheckConstraint("invested_value > 0", name="positive_invested_value"),
        CheckConstraint("current_value > 0", name="positive_current_value"),
    )
    
    @property
    def profit_loss(self):
        return float(self.current_value) - float(self.invested_value)
    
    @property
    def profit_loss_percentage(self):
        return (self.profit_loss / float(self.invested_value)) * 100
    
    def __repr__(self):
        return f"<MutualFundHolding(id={self.id}, scheme={self.scheme_name})>"