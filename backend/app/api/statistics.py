"""
Statistics API endpoints.

This module provides endpoints for dashboard statistics, rolling averages,
and brand/grade comparisons with proper formatting for different unit systems.
"""
from datetime import date, datetime, timedelta
from typing import Optional, List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session
from sqlalchemy import and_
from pydantic import BaseModel

from ..database.connection import get_db
from .auth import get_current_user
from ..models.user import User
from ..models.vehicle import Vehicle
from ..models.fuel_entry import FuelEntry
from ..core.calculations import FuelStatistics
from ..core.formatting import StatisticsFormatter, DisplayFormatter
from ..core.cache import cached_statistics


router = APIRouter(tags=["statistics"])


def require_authenticated_user(request: Request, db: Session = Depends(get_db)) -> User:
    """Dependency to require authenticated user."""
    user = get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="Authentication required")
    return user


# Pydantic models for responses
class DashboardStatsResponse(BaseModel):
    """Response model for dashboard statistics."""
    period_days: int
    vehicle_id: Optional[int]
    vehicle_name: Optional[str]
    fill_up_count: int
    average_cost_per_unit: Optional[str]
    average_consumption: Optional[str]
    average_distance_per_day: Optional[str]
    average_cost_per_distance: Optional[str]
    total_spend: Optional[str]
    total_distance: Optional[str]


class BrandStatisticResponse(BaseModel):
    """Response model for brand/grade statistics."""
    fuel_brand: str
    fuel_grade: str
    fill_up_count: int
    average_cost_per_unit: Optional[str]
    average_consumption: Optional[str]
    average_cost_per_distance: Optional[str]
    total_spend: Optional[str]
    total_quantity: Optional[str]


class ChartDataPoint(BaseModel):
    """Response model for chart data points."""
    date: str
    value: Optional[float]


class ChartDataResponse(BaseModel):
    """Response model for chart data."""
    cost_over_time: List[ChartDataPoint]
    consumption_over_time: List[ChartDataPoint]


@router.get("/dashboard", response_model=DashboardStatsResponse)
@cached_statistics(ttl=300)  # Cache for 5 minutes
def get_dashboard_statistics(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user),
    vehicle_id: Optional[int] = Query(None, description="Filter by vehicle ID (all vehicles if not specified)"),
    period_days: int = Query(30, ge=1, le=365, description="Number of days to include in statistics"),
    unit_system: str = Query("metric", regex="^(metric|imperial)$", description="Unit system for display"),
    currency: str = Query("USD", description="Currency code for formatting")
):
    """Get dashboard statistics with proper formatting for the specified unit system."""
    
    # Verify vehicle belongs to user if specified
    vehicle_name = None
    if vehicle_id:
        vehicle = db.query(Vehicle).filter(
            and_(Vehicle.id == vehicle_id, Vehicle.user_id == current_user.id)
        ).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
        vehicle_name = vehicle.name
    
    # Get fuel entries for the period
    from ..core.calculations import get_entries_for_period
    entries = get_entries_for_period(
        session=db,
        user_id=current_user.id,
        vehicle_id=vehicle_id,
        days=period_days
    )
    
    # Calculate rolling averages
    raw_stats = FuelStatistics.calculate_rolling_averages(entries, period_days)
    
    # Format statistics for display
    formatted_stats = StatisticsFormatter.format_rolling_averages(
        raw_stats, unit_system, currency
    )
    
    return DashboardStatsResponse(
        period_days=period_days,
        vehicle_id=vehicle_id,
        vehicle_name=vehicle_name,
        fill_up_count=raw_stats.get('fill_up_count', 0),
        average_cost_per_unit=formatted_stats.get('average_cost_per_unit'),
        average_consumption=formatted_stats.get('average_consumption'),
        average_distance_per_day=formatted_stats.get('average_distance_per_day'),
        average_cost_per_distance=formatted_stats.get('average_cost_per_distance'),
        total_spend=formatted_stats.get('total_spend'),
        total_distance=formatted_stats.get('total_distance')
    )


@router.get("/brand-comparison", response_model=List[BrandStatisticResponse])
@cached_statistics(ttl=600)  # Cache for 10 minutes (less frequent changes)
def get_brand_comparison(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user),
    vehicle_id: Optional[int] = Query(None, description="Filter by vehicle ID (all vehicles if not specified)"),
    unit_system: str = Query("metric", regex="^(metric|imperial)$", description="Unit system for display"),
    currency: str = Query("USD", description="Currency code for formatting")
):
    """Get brand/grade comparison statistics with proper formatting."""
    
    # Verify vehicle belongs to user if specified
    if vehicle_id:
        vehicle = db.query(Vehicle).filter(
            and_(Vehicle.id == vehicle_id, Vehicle.user_id == current_user.id)
        ).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
    
    # Get all fuel entries for brand comparison
    query = db.query(FuelEntry).filter(FuelEntry.user_id == current_user.id)
    if vehicle_id:
        query = query.filter(FuelEntry.vehicle_id == vehicle_id)
    entries = query.all()
    
    # Calculate brand/grade statistics
    raw_stats = FuelStatistics.calculate_brand_grade_statistics(entries)
    
    # Format statistics for display
    formatted_stats = StatisticsFormatter.format_brand_statistics(
        raw_stats, unit_system, currency
    )
    
    # Convert to response models
    response_data = []
    for stat in formatted_stats:
        response_data.append(BrandStatisticResponse(
            fuel_brand=stat['fuel_brand'],
            fuel_grade=stat['fuel_grade'],
            fill_up_count=stat['fill_up_count'],
            average_cost_per_unit=stat.get('average_cost_per_unit'),
            average_consumption=stat.get('average_consumption'),
            average_cost_per_distance=stat.get('average_cost_per_distance'),
            total_spend=stat.get('total_spend'),
            total_quantity=stat.get('total_quantity')
        ))
    
    return response_data


@router.get("/chart-data", response_model=ChartDataResponse)
@cached_statistics(ttl=300)  # Cache for 5 minutes
def get_chart_data(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_authenticated_user),
    vehicle_id: Optional[int] = Query(None, description="Filter by vehicle ID (all vehicles if not specified)"),
    period_days: int = Query(90, ge=7, le=365, description="Number of days to include in chart data"),
    unit_system: str = Query("metric", regex="^(metric|imperial)$", description="Unit system for calculations")
):
    """Get chart data for cost and consumption over time."""
    
    # Verify vehicle belongs to user if specified
    if vehicle_id:
        vehicle = db.query(Vehicle).filter(
            and_(Vehicle.id == vehicle_id, Vehicle.user_id == current_user.id)
        ).first()
        if not vehicle:
            raise HTTPException(status_code=404, detail="Vehicle not found")
    
    # Get fuel entries for the period
    end_date = date.today()
    start_date = end_date - timedelta(days=period_days)
    
    query = db.query(FuelEntry).filter(
        and_(
            FuelEntry.user_id == current_user.id,
            FuelEntry.date >= start_date,
            FuelEntry.date <= end_date
        )
    ).order_by(FuelEntry.date)
    
    if vehicle_id:
        query = query.filter(FuelEntry.vehicle_id == vehicle_id)
    
    entries = query.all()
    
    # Calculate metrics for each entry and build chart data
    cost_data = []
    consumption_data = []
    
    for entry in entries:
        # Get previous entry for calculations
        from ..core.calculations import get_previous_fuel_entry
        previous_entry = get_previous_fuel_entry(
            db, current_user.id, entry.vehicle_id, entry.date, entry.id
        )
        
        # Calculate metrics
        from ..core.calculations import FuelCalculations
        metrics = FuelCalculations.calculate_all_metrics(entry, previous_entry)
        
        date_str = entry.date.isoformat()
        
        # Cost per unit (convert to imperial if needed)
        unit_price = metrics['unit_price']
        if unit_system == 'imperial' and unit_price is not None:
            # Convert from price per liter to price per gallon
            unit_price = float(unit_price) * float(DisplayFormatter.LITERS_PER_GALLON)
        
        cost_data.append(ChartDataPoint(
            date=date_str,
            value=float(unit_price) if unit_price is not None else None
        ))
        
        # Consumption (use appropriate metric for unit system)
        if unit_system == 'metric':
            consumption = metrics['consumption_l100km']
        else:  # imperial
            consumption = metrics['consumption_mpg']
        
        consumption_data.append(ChartDataPoint(
            date=date_str,
            value=float(consumption) if consumption is not None else None
        ))
    
    return ChartDataResponse(
        cost_over_time=cost_data,
        consumption_over_time=consumption_data
    )