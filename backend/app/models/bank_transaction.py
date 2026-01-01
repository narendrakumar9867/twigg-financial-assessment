from sqlalchemy import Column, String, Numeric, Date, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import uuid

from app.db.database import Base

class BankTransaction(Base):
    __tablename__ = "bank_transactions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    category = Column(String, nullable=False)
    merchant = Column(String, nullable=False)
    transaction_date = Column(Date, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    user = relationship("User", back_populates="bank_transactions")
    
    __table_args__ = (
        CheckConstraint("amount != 0", name="valid_amount"),
        CheckConstraint("category IN ('food', 'travel', 'shopping', 'bills', 'other')", name="valid_category"),
    )
    
    def __repr__(self):
        return f"<BankTransaction(id={self.id}, amount={self.amount}, category={self.category})>"
    