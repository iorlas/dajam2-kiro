"""
Fuel entry model for tracking fuel fill-ups.
"""
from sqlalchemy import Column, String, Integer, Date, Numeric, Text, ForeignKey, Index
from sqlalchemy.orm import relationship
from .base import BaseModel


class FuelEntry(BaseModel):
    """Fuel entry model for storing fuel fill-up information."""
    __tablename__ = "fuel_entries"
    
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id", ondelete="CASCADE"), nullable=False, index=True)
    date = Column(Date, nullable=False, index=True)
    odometer_reading = Column(Integer, nullable=False)
    station_name = Column(String(100), nullable=False)
    fuel_brand = Column(String(50), nullable=False, index=True)
    fuel_grade = Column(String(30), nullable=False, index=True)
    quantity_liters = Column(Numeric(8, 3), nullable=False)
    total_amount = Column(Numeric(10, 2), nullable=False)
    notes = Column(Text)
    
    # Relationships
    user = relationship("User", back_populates="fuel_entries")
    vehicle = relationship("Vehicle", back_populates="fuel_entries")
    
    # Composite indexes for common queries
    __table_args__ = (
        Index("idx_fuel_entries_user_vehicle_date", "user_id", "vehicle_id", "date"),
        Index("idx_fuel_entries_user_date", "user_id", "date"),
        Index("idx_fuel_entries_vehicle_odometer", "vehicle_id", "odometer_reading"),
    )
    
    def __repr__(self):
        return f"<FuelEntry(id={self.id}, vehicle_id={self.vehicle_id}, date='{self.date}', odometer={self.odometer_reading})>"