from sqlalchemy import Column, String, Integer, Numeric, Date, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base

class EquityHolding(Base):
    __tablename__ = "equity_holdings"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    stock_name = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    current_price = Column(Numeric(10, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User", back_populates="equity_holdings")
    
    __table_args__ = (
        CheckConstraint("quantity > 0", name="positive_quantity"),
        CheckConstraint("current_price > 0", name="positive_current_price"),
    )
    
    @property
    def current_total_value(self):
        return float(self.current_price) * self.quantity
    
    def __repr__(self):
        return f"<EquityHolding(id={self.id}, stock={self.stock_name}, qty={self.quantity})>"
    