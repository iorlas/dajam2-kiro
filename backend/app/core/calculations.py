"""
Fuel consumption and cost calculation functions.

This module implements all per-fill calculation functions as specified in requirements 5.1-5.5,
and aggregation/statistics functions as specified in requirements 6.1-6.4.
All calculations use metric units (km, L) as canonical format and can be converted for display.
"""
from typing import Optional, Dict, Any, List
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime, timedelta
from ..models.fuel_entry import FuelEntry


class FuelCalculations:
    """Core calculation functions for fuel entries."""
    
    @staticmethod
    def calculate_distance_since_last(
        current_odometer: int, 
        previous_odometer: Optional[int]
    ) -> Optional[int]:
        """
        Calculate distance traveled since last fill-up.
        
        Args:
            current_odometer: Current odometer reading in km
            previous_odometer: Previous odometer reading in km
        
        Returns:
            Distance in km, or None if no previous entry
            
        Requirements: 5.1 - Distance calculation
        """
        if previous_odometer is None:
            return None
            
        distance = current_odometer - previous_odometer
        return distance if distance > 0 else None
    
    @staticmethod
    def calculate_unit_price(total_amount: Decimal, quantity_liters: Decimal) -> Decimal:
        """
        Calculate unit price per liter.
        
        Args:
            total_amount: Total amount paid
            quantity_liters: Quantity in liters
            
        Returns:
            Price per liter
            
        Requirements: 5.2 - Unit price calculation
        """
        if quantity_liters <= 0:
            raise ValueError("Quantity must be greater than zero")
            
        unit_price = total_amount / quantity_liters
        # Round to 3 decimal places for price precision
        return unit_price.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)
    
    @staticmethod
    def calculate_consumption_l100km(
        quantity_liters: Decimal, 
        distance_km: Optional[int]
    ) -> Optional[Decimal]:
        """
        Calculate fuel consumption in L/100km.
        
        Args:
            quantity_liters: Fuel quantity in liters
            distance_km: Distance traveled in km
            
        Returns:
            Consumption in L/100km, or None if distance not available
            
        Requirements: 5.3 - Consumption calculation (L/100km)
        """
        if distance_km is None or distance_km <= 0:
            return None
            
        consumption = (quantity_liters / Decimal(str(distance_km))) * 100
        # Round to 1 decimal place as per requirements 5.6
        return consumption.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    
    @staticmethod
    def calculate_consumption_mpg(
        quantity_liters: Decimal, 
        distance_km: Optional[int]
    ) -> Optional[Decimal]:
        """
        Calculate fuel consumption in MPG (US gallons).
        
        Args:
            quantity_liters: Fuel quantity in liters
            distance_km: Distance traveled in km
            
        Returns:
            Consumption in MPG, or None if distance not available
            
        Requirements: 5.4 - Imperial consumption calculation (MPG)
        """
        if distance_km is None or distance_km <= 0:
            return None
        
        # Convert to imperial units
        # 1 US gallon = 3.78541 L, 1 mile = 1.60934 km
        LITERS_PER_GALLON = Decimal('3.78541')
        KM_PER_MILE = Decimal('1.60934')
        
        distance_miles = Decimal(str(distance_km)) / KM_PER_MILE
        quantity_gallons = quantity_liters / LITERS_PER_GALLON
        
        mpg = distance_miles / quantity_gallons
        # Round to 1 decimal place as per requirements 5.7
        return mpg.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    
    @staticmethod
    def calculate_cost_per_km(
        total_amount: Decimal, 
        distance_km: Optional[int]
    ) -> Optional[Decimal]:
        """
        Calculate cost per kilometer.
        
        Args:
            total_amount: Total amount paid
            distance_km: Distance traveled in km
            
        Returns:
            Cost per km, or None if distance not available
            
        Requirements: 5.5 - Cost per distance calculation
        """
        if distance_km is None or distance_km <= 0:
            return None
            
        cost_per_km = total_amount / Decimal(str(distance_km))
        # Round to 3 decimal places for cost precision
        return cost_per_km.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)
    
    @staticmethod
    def calculate_cost_per_mile(
        total_amount: Decimal, 
        distance_km: Optional[int]
    ) -> Optional[Decimal]:
        """
        Calculate cost per mile.
        
        Args:
            total_amount: Total amount paid
            distance_km: Distance traveled in km
            
        Returns:
            Cost per mile, or None if distance not available
            
        Requirements: 5.5 - Cost per distance calculation (imperial)
        """
        if distance_km is None or distance_km <= 0:
            return None
        
        # Convert km to miles: 1 mile = 1.60934 km
        KM_PER_MILE = Decimal('1.60934')
        distance_miles = Decimal(str(distance_km)) / KM_PER_MILE
        
        cost_per_mile = total_amount / distance_miles
        # Round to 3 decimal places for cost precision
        return cost_per_mile.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP)
    
    @staticmethod
    def calculate_all_metrics(
        current_entry: FuelEntry, 
        previous_entry: Optional[FuelEntry]
    ) -> Dict[str, Any]:
        """
        Calculate all metrics for a fuel entry.
        
        Args:
            current_entry: Current fuel entry
            previous_entry: Previous fuel entry for the same vehicle
            
        Returns:
            Dictionary containing all calculated metrics
            
        Requirements: 5.1, 5.2, 5.3, 5.4, 5.5 - Complete metrics calculation
        """
        # Get previous odometer reading
        previous_odometer = previous_entry.odometer_reading if previous_entry else None
        
        # Calculate distance since last fill-up
        distance_km = FuelCalculations.calculate_distance_since_last(
            current_entry.odometer_reading, 
            previous_odometer
        )
        
        # Calculate unit price (always available)
        unit_price = FuelCalculations.calculate_unit_price(
            current_entry.total_amount, 
            current_entry.quantity_liters
        )
        
        # Calculate consumption metrics (only if distance available)
        consumption_l100km = FuelCalculations.calculate_consumption_l100km(
            current_entry.quantity_liters, 
            distance_km
        )
        
        consumption_mpg = FuelCalculations.calculate_consumption_mpg(
            current_entry.quantity_liters, 
            distance_km
        )
        
        # Calculate cost per distance metrics (only if distance available)
        cost_per_km = FuelCalculations.calculate_cost_per_km(
            current_entry.total_amount, 
            distance_km
        )
        
        cost_per_mile = FuelCalculations.calculate_cost_per_mile(
            current_entry.total_amount, 
            distance_km
        )
        
        return {
            "distance_since_last": distance_km,
            "unit_price": float(unit_price),
            "consumption_l100km": float(consumption_l100km) if consumption_l100km else None,
            "consumption_mpg": float(consumption_mpg) if consumption_mpg else None,
            "cost_per_km": float(cost_per_km) if cost_per_km else None,
            "cost_per_mile": float(cost_per_mile) if cost_per_mile else None,
        }


class FuelStatistics:
    """Aggregation and statistics calculation functions."""
    
    @staticmethod
    def calculate_rolling_averages(
        entries: List[FuelEntry], 
        days: int = 30
    ) -> Dict[str, Any]:
        """
        Calculate rolling averages for the specified time period.
        
        Args:
            entries: List of fuel entries (should be filtered by date range)
            days: Number of days for rolling calculation (default 30)
            
        Returns:
            Dictionary containing rolling averages and totals
            
        Requirements: 6.1, 6.2 - Rolling statistics calculation
        """
        if not entries:
            return {
                "average_cost_per_liter": None,
                "average_consumption": None,
                "average_distance_per_day": None,
                "average_cost_per_km": None,
                "total_spend": Decimal('0'),
                "total_distance": 0,
                "period_days": days,
                "fill_up_count": 0
            }
        
        # Sort entries by date to ensure proper calculation
        sorted_entries = sorted(entries, key=lambda e: (e.date, e.id))
        
        # Calculate totals
        total_spend = sum(entry.total_amount for entry in sorted_entries)
        total_quantity = sum(entry.quantity_liters for entry in sorted_entries)
        
        # Calculate total distance (sum of distances between consecutive entries per vehicle)
        total_distance = 0
        consumption_entries = []  # Entries that have distance calculations
        
        # Group entries by vehicle to calculate distances correctly
        entries_by_vehicle = {}
        for entry in sorted_entries:
            if entry.vehicle_id not in entries_by_vehicle:
                entries_by_vehicle[entry.vehicle_id] = []
            entries_by_vehicle[entry.vehicle_id].append(entry)
        
        # Calculate distances within each vehicle
        for vehicle_id, vehicle_entries in entries_by_vehicle.items():
            # Sort entries for this vehicle by date
            vehicle_entries.sort(key=lambda e: (e.date, e.id))
            
            # Calculate distances between consecutive entries for this vehicle
            for i in range(1, len(vehicle_entries)):
                current_entry = vehicle_entries[i]
                previous_entry = vehicle_entries[i-1]
                
                distance = FuelCalculations.calculate_distance_since_last(
                    current_entry.odometer_reading,
                    previous_entry.odometer_reading
                )
                if distance:
                    total_distance += distance
                    consumption_entries.append((current_entry, distance))
        
        # Calculate averages
        average_cost_per_liter = None
        if total_quantity > 0:
            avg_cost = total_spend / total_quantity
            average_cost_per_liter = float(avg_cost.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
        
        average_consumption = None
        if consumption_entries:
            # Calculate weighted average consumption
            total_consumption_weighted = Decimal('0')
            total_distance_for_consumption = 0
            
            for entry, distance in consumption_entries:
                consumption = FuelCalculations.calculate_consumption_l100km(
                    entry.quantity_liters, distance
                )
                if consumption:
                    total_consumption_weighted += consumption * Decimal(str(distance))
                    total_distance_for_consumption += distance
            
            if total_distance_for_consumption > 0:
                avg_consumption = total_consumption_weighted / Decimal(str(total_distance_for_consumption))
                average_consumption = float(avg_consumption.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
        
        average_distance_per_day = None
        if total_distance > 0 and days > 0:
            avg_distance = total_distance / days
            average_distance_per_day = round(avg_distance, 1)
        
        average_cost_per_km = None
        if total_distance > 0:
            avg_cost_km = total_spend / Decimal(str(total_distance))
            average_cost_per_km = float(avg_cost_km.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
        
        return {
            "average_cost_per_liter": average_cost_per_liter,
            "average_consumption": average_consumption,
            "average_distance_per_day": average_distance_per_day,
            "average_cost_per_km": average_cost_per_km,
            "total_spend": float(total_spend),
            "total_distance": total_distance,
            "period_days": days,
            "fill_up_count": len(sorted_entries)
        }
    
    @staticmethod
    def calculate_brand_grade_statistics(entries: List[FuelEntry]) -> List[Dict[str, Any]]:
        """
        Calculate statistics grouped by brand and grade.
        
        Args:
            entries: List of fuel entries
            
        Returns:
            List of dictionaries containing brand/grade statistics
            
        Requirements: 6.3, 6.4 - Brand and grade comparison functions
        """
        if not entries:
            return []
        
        # Group entries by brand and grade
        brand_grade_groups = {}
        
        for entry in entries:
            key = (entry.fuel_brand, entry.fuel_grade)
            if key not in brand_grade_groups:
                brand_grade_groups[key] = []
            brand_grade_groups[key].append(entry)
        
        statistics = []
        
        for (brand, grade), group_entries in brand_grade_groups.items():
            # Sort entries by date for distance calculations
            sorted_entries = sorted(group_entries, key=lambda e: (e.date, e.id))
            
            # Calculate totals for this brand/grade
            total_spend = sum(entry.total_amount for entry in sorted_entries)
            total_quantity = sum(entry.quantity_liters for entry in sorted_entries)
            fill_up_count = len(sorted_entries)
            
            # Calculate average cost per liter
            average_cost_per_liter = None
            if total_quantity > 0:
                avg_cost = total_spend / total_quantity
                average_cost_per_liter = float(avg_cost.quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))
            
            # Calculate consumption and cost per km (need distance calculations)
            consumption_data = []
            cost_per_km_data = []
            
            # Find all entries with distance calculations for this brand/grade
            all_entries_by_vehicle = {}
            for entry in entries:  # Use all entries to find previous entries
                if entry.vehicle_id not in all_entries_by_vehicle:
                    all_entries_by_vehicle[entry.vehicle_id] = []
                all_entries_by_vehicle[entry.vehicle_id].append(entry)
            
            # Sort entries by vehicle and date
            for vehicle_entries in all_entries_by_vehicle.values():
                vehicle_entries.sort(key=lambda e: (e.date, e.id))
            
            for entry in sorted_entries:
                # Find previous entry for the same vehicle
                vehicle_entries = all_entries_by_vehicle[entry.vehicle_id]
                entry_index = next(i for i, e in enumerate(vehicle_entries) if e.id == entry.id)
                
                if entry_index > 0:
                    previous_entry = vehicle_entries[entry_index - 1]
                    distance = FuelCalculations.calculate_distance_since_last(
                        entry.odometer_reading,
                        previous_entry.odometer_reading
                    )
                    
                    if distance:
                        # Calculate consumption for this entry
                        consumption = FuelCalculations.calculate_consumption_l100km(
                            entry.quantity_liters, distance
                        )
                        if consumption:
                            consumption_data.append(float(consumption))
                        
                        # Calculate cost per km for this entry
                        cost_per_km = FuelCalculations.calculate_cost_per_km(
                            entry.total_amount, distance
                        )
                        if cost_per_km:
                            cost_per_km_data.append(float(cost_per_km))
            
            # Calculate averages for consumption and cost per km
            average_consumption = None
            if consumption_data:
                average_consumption = round(sum(consumption_data) / len(consumption_data), 1)
            
            average_cost_per_km = None
            if cost_per_km_data:
                avg_cost_km = sum(cost_per_km_data) / len(cost_per_km_data)
                average_cost_per_km = round(avg_cost_km, 3)
            
            statistics.append({
                "fuel_brand": brand,
                "fuel_grade": grade,
                "fill_up_count": fill_up_count,
                "average_cost_per_liter": average_cost_per_liter,
                "average_consumption": average_consumption,
                "average_cost_per_km": average_cost_per_km,
                "total_spend": float(total_spend),
                "total_quantity": float(total_quantity)
            })
        
        # Sort by brand, then grade
        statistics.sort(key=lambda x: (x["fuel_brand"], x["fuel_grade"]))
        
        return statistics


def get_previous_fuel_entry(
    session, 
    user_id: int, 
    vehicle_id: int, 
    entry_date, 
    exclude_id: Optional[int] = None
) -> Optional[FuelEntry]:
    """
    Get the previous fuel entry for a vehicle before the given date.
    
    Args:
        session: Database session
        user_id: User ID
        vehicle_id: Vehicle ID
        entry_date: Date of current entry
        exclude_id: Entry ID to exclude (for updates)
        
    Returns:
        Previous fuel entry or None
    """
    from sqlalchemy import and_
    
    query = session.query(FuelEntry).filter(
        and_(
            FuelEntry.user_id == user_id,
            FuelEntry.vehicle_id == vehicle_id,
            FuelEntry.date < entry_date
        )
    )
    
    if exclude_id:
        query = query.filter(FuelEntry.id != exclude_id)
    
    # Get the most recent entry before the given date
    # Use limit(1) for better performance with large datasets
    return query.order_by(FuelEntry.date.desc(), FuelEntry.id.desc()).limit(1).first()


def get_entries_for_period(
    session,
    user_id: int,
    vehicle_id: Optional[int] = None,
    days: int = 30
) -> List[FuelEntry]:
    """
    Get fuel entries for a specific time period.
    
    Args:
        session: Database session
        user_id: User ID
        vehicle_id: Vehicle ID (optional, None for all vehicles)
        days: Number of days to look back
        
    Returns:
        List of fuel entries within the period
    """
    from sqlalchemy import and_
    from datetime import datetime, timedelta
    
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=days)
    
    # Use optimized query with proper index usage
    query = session.query(FuelEntry).filter(
        and_(
            FuelEntry.user_id == user_id,
            FuelEntry.date >= start_date,
            FuelEntry.date <= end_date
        )
    )
    
    if vehicle_id:
        query = query.filter(FuelEntry.vehicle_id == vehicle_id)
    
    # Order by date and id for consistent results and index usage
    return query.order_by(FuelEntry.date.asc(), FuelEntry.id.asc()).all()