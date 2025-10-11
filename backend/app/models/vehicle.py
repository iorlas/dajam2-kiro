"""
Vehicle model for managing user vehicles.
"""
from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Vehicle(BaseModel):
    """Vehicle model for storing vehicle information."""
    __tablename__ = "vehicles"
    
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(100), nullable=False)
    make = Column(String(50))
    model = Column(String(50))
    year = Column(Integer)
    fuel_type = Column(String(20))
    
    # Relationships
    user = relationship("User", back_populates="vehicles")
    fuel_entries = relationship("FuelEntry", back_populates="vehicle", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Vehicle(id={self.id}, name='{self.name}', user_id={self.user_id})>"