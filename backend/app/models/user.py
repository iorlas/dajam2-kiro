"""
User model for authentication and profile management.
"""
from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from .base import BaseModel


class User(BaseModel):
    """User model for storing user account information."""
    __tablename__ = "users"
    
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    display_name = Column(String(100))
    preferred_currency = Column(String(3), default="USD")
    preferred_distance_unit = Column(String(2), default="km")
    preferred_volume_unit = Column(String(3), default="L")
    timezone = Column(String(50))
    
    # Relationships
    vehicles = relationship("Vehicle", back_populates="user", cascade="all, delete-orphan")
    fuel_entries = relationship("FuelEntry", back_populates="user", cascade="all, delete-orphan")
    auth_sessions = relationship("AuthSession", back_populates="user", cascade="all, delete-orphan")
    auth_events = relationship("AuthEvent", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}')>"