"""
Authentication session model for session management.
"""
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base


class AuthSession(Base):
    """Authentication session model for managing user sessions."""
    __tablename__ = "auth_sessions"
    
    id = Column(String(255), primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    expires_at = Column(DateTime, nullable=False, index=True)
    
    # Relationships
    user = relationship("User", back_populates="auth_sessions")
    
    def __repr__(self):
        return f"<AuthSession(id='{self.id}', user_id={self.user_id}, expires_at='{self.expires_at}')>"