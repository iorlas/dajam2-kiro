"""
Authentication event model for audit logging.
"""
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base


class AuthEvent(Base):
    """Authentication event model for logging authentication activities."""
    __tablename__ = "auth_events"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    event_type = Column(String(50), nullable=False, index=True)
    ip_address = Column(String(45))
    user_agent = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    # Relationships
    user = relationship("User", back_populates="auth_events")
    
    def __repr__(self):
        return f"<AuthEvent(id={self.id}, user_id={self.user_id}, event_type='{self.event_type}')>"