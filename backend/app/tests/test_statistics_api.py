"""
Integration tests for statistics API endpoints.

This module tests the statistics API endpoints including dashboard statistics,
brand comparison, and chart data endpoints with proper authentication and data validation.
"""
import pytest
from datetime import date, timedelta
from decimal import Decimal
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.models import Base, User, Vehicle, FuelEntry, AuthSession, AuthEvent
from app.database.connection import get_db
from app.api.statistics import require_authenticated_user
from main import app


# Test database setup
@pytest.fixture(scope="function")
def test_db():
    """Create a test database with all tables."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False}
    )
    # Create all tables
    Base.metadata.create_all(engine)
    
    # Create session factory
    TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    def override_get_db():
        """Override database dependency for testing."""
        db = TestSessionLocal()
        try:
            yield db
        finally:
            db.close()
    
    # Override the dependency
    app.dependency_overrides[get_db] = override_get_db
    
    # Return session factory for direct use in tests
    yield TestSessionLocal
    
    # Clean up
    app.dependency_overrides.clear()


@pytest.fixture(scope="function")
def db(test_db):
    """Create a test database session."""
    session = test_db()
    yield session
    session.close()


@pytest.fixture(scope="function")
def test_user(db):
    """Create a test user."""
    user = User(
        email="test@example.com",
        password_hash="hashed_password",
        display_name="Test User",
        preferred_currency="USD",
        preferred_distance_unit="km",
        preferred_volume_unit="L"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@pytest.fixture(scope="function")
def client(test_db, test_user):
    """Create a test client with authentication bypassed."""
    # Override authentication to return test user
    def mock_auth():
        return test_user
    
    app.dependency_overrides[require_authenticated_user] = mock_auth
    
    client = TestClient(app)
    yield client
    
    # Clean up
    if require_authenticated_user in app.dependency_overrides:
        del app.dependency_overrides[require_authenticated_user]


class TestStatisticsAPI:
    """Integration tests for statistics API endpoints."""
    
    def create_test_vehicle(self, db: Session, user: User, name: str = "Test Car") -> Vehicle:
        """Create a test vehicle."""
        vehicle = Vehicle(
            user_id=user.id,
            name=name,
            make="Toyota",
            model="Camry",
            year=2020,
            fuel_type="Regular"
        )
        db.add(vehicle)
        db.commit()
        db.refresh(vehicle)
        return vehicle
    
    def create_test_fuel_entry(
        self, 
        db: Session, 
        user: User, 
        vehicle: Vehicle,
        entry_date: date,
        odometer: int,
        quantity: float = 50.0,
        amount: float = 75.0,
        brand: str = "Shell",
        grade: str = "Regular"
    ) -> FuelEntry:
        """Create a test fuel entry."""
        entry = FuelEntry(
            user_id=user.id,
            vehicle_id=vehicle.id,
            date=entry_date,
            odometer_reading=odometer,
            station_name="Test Station",
            fuel_brand=brand,
            fuel_grade=grade,
            quantity_liters=Decimal(str(quantity)),
            total_amount=Decimal(str(amount)),
            notes="Test entry"
        )
        db.add(entry)
        db.commit()
        db.refresh(entry)
        return entry
    
    def test_dashboard_statistics_empty_data(self, client: TestClient, test_user: User):
        """Test dashboard statistics with no fuel entries."""
        # Requirements: 7.1, 7.2
        response = client.get("/api/statistics/dashboard")
        assert response.status_code == 200
        
        data = response.json()
        assert data["period_days"] == 30
        assert data["vehicle_id"] is None
        assert data["vehicle_name"] is None
        assert data["fill_up_count"] == 0
        assert data["average_cost_per_unit"] is None
        assert data["average_consumption"] is None
        assert data["total_spend"] == "$0.00"
        assert data["total_distance"] == "0 km"
    
    def test_dashboard_statistics_with_data(self, client: TestClient, db: Session, test_user: User):
        """Test dashboard statistics with fuel entries."""
        # Requirements: 7.1, 7.2
        vehicle = self.create_test_vehicle(db, test_user)
        
        # Create fuel entries with distance calculations
        today = date.today()
        self.create_test_fuel_entry(
            db, test_user, vehicle, 
            today - timedelta(days=5), 
            10000, 45.0, 67.50
        )
        self.create_test_fuel_entry(
            db, test_user, vehicle, 
            today - timedelta(days=2), 
            10500, 48.0, 72.00
        )
        
        response = client.get("/api/statistics/dashboard?period_days=30")
        assert response.status_code == 200
        
        data = response.json()
        assert data["period_days"] == 30
        assert data["fill_up_count"] == 2
        assert data["average_cost_per_unit"] is not None
        assert "$" in data["average_cost_per_unit"]
        assert "/L" in data["average_cost_per_unit"]
        assert data["total_spend"] is not None
        assert "$" in data["total_spend"]
    
    def test_dashboard_statistics_vehicle_filter(self, client: TestClient, db: Session, test_user: User):
        """Test dashboard statistics filtered by vehicle."""
        # Requirements: 7.4, 7.5
        vehicle1 = self.create_test_vehicle(db, test_user, "Car 1")
        vehicle2 = self.create_test_vehicle(db, test_user, "Car 2")
        
        today = date.today()
        # Add entries for both vehicles
        self.create_test_fuel_entry(
            db, test_user, vehicle1, today - timedelta(days=3), 10000, 50.0, 75.0
        )
        self.create_test_fuel_entry(
            db, test_user, vehicle2, today - timedelta(days=2), 20000, 40.0, 60.0
        )
        
        # Test filtering by vehicle1
        response = client.get(f"/api/statistics/dashboard?vehicle_id={vehicle1.id}")
        assert response.status_code == 200
        
        data = response.json()
        assert data["vehicle_id"] == vehicle1.id
        assert data["vehicle_name"] == "Car 1"
        assert data["fill_up_count"] == 1
    
    def test_dashboard_statistics_imperial_units(self, client: TestClient, db: Session, test_user: User):
        """Test dashboard statistics with imperial unit system."""
        # Requirements: 7.1, 7.2
        vehicle = self.create_test_vehicle(db, test_user)
        
        today = date.today()
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=3), 10000, 50.0, 75.0
        )
        
        response = client.get("/api/statistics/dashboard?unit_system=imperial")
        assert response.status_code == 200
        
        data = response.json()
        assert data["fill_up_count"] == 1
        # Should show price per gallon instead of per liter
        if data["average_cost_per_unit"]:
            assert "/gal" in data["average_cost_per_unit"]
    
    def test_dashboard_statistics_invalid_vehicle(self, client: TestClient, test_user: User):
        """Test dashboard statistics with invalid vehicle ID."""
        response = client.get("/api/statistics/dashboard?vehicle_id=99999")
        assert response.status_code == 404
        assert response.json()["detail"] == "Vehicle not found"
    
    def test_brand_comparison_empty_data(self, client: TestClient, test_user: User):
        """Test brand comparison with no fuel entries."""
        # Requirements: 7.6
        response = client.get("/api/statistics/brand-comparison")
        assert response.status_code == 200
        
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 0
    
    def test_brand_comparison_with_data(self, client: TestClient, db: Session, test_user: User):
        """Test brand comparison with multiple brands and grades."""
        # Requirements: 7.6
        vehicle = self.create_test_vehicle(db, test_user)
        
        today = date.today()
        # Create entries with different brands and grades
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=10), 
            10000, 50.0, 75.0, "Shell", "Regular"
        )
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=8), 
            10500, 48.0, 76.80, "Shell", "Regular"
        )
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=5), 
            11000, 45.0, 72.00, "BP", "Premium"
        )
        
        response = client.get("/api/statistics/brand-comparison")
        assert response.status_code == 200
        
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 2  # Shell Regular and BP Premium
        
        # Check data structure
        for brand_stat in data:
            assert "fuel_brand" in brand_stat
            assert "fuel_grade" in brand_stat
            assert "fill_up_count" in brand_stat
            assert brand_stat["fill_up_count"] > 0
    
    def test_brand_comparison_imperial_units(self, client: TestClient, db: Session, test_user: User):
        """Test brand comparison with imperial unit system."""
        # Requirements: 7.6
        vehicle = self.create_test_vehicle(db, test_user)
        
        today = date.today()
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=5), 
            10000, 50.0, 75.0, "Shell", "Regular"
        )
        
        response = client.get("/api/statistics/brand-comparison?unit_system=imperial")
        assert response.status_code == 200
        
        data = response.json()
        assert len(data) == 1
        
        brand_stat = data[0]
        # Should show imperial units
        if brand_stat.get("average_cost_per_unit"):
            assert "/gal" in brand_stat["average_cost_per_unit"]
        if brand_stat.get("total_quantity"):
            assert "gal" in brand_stat["total_quantity"]
    
    def test_chart_data_empty_data(self, client: TestClient, test_user: User):
        """Test chart data with no fuel entries."""
        response = client.get("/api/statistics/chart-data")
        assert response.status_code == 200
        
        data = response.json()
        assert "cost_over_time" in data
        assert "consumption_over_time" in data
        assert isinstance(data["cost_over_time"], list)
        assert isinstance(data["consumption_over_time"], list)
        assert len(data["cost_over_time"]) == 0
        assert len(data["consumption_over_time"]) == 0
    
    def test_chart_data_with_entries(self, client: TestClient, db: Session, test_user: User):
        """Test chart data with fuel entries."""
        vehicle = self.create_test_vehicle(db, test_user)
        
        today = date.today()
        # Create entries for chart data
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=10), 
            10000, 50.0, 75.0
        )
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=5), 
            10500, 48.0, 72.00
        )
        
        response = client.get("/api/statistics/chart-data?period_days=30")
        assert response.status_code == 200
        
        data = response.json()
        assert len(data["cost_over_time"]) == 2
        assert len(data["consumption_over_time"]) == 2
        
        # Check data point structure
        cost_point = data["cost_over_time"][0]
        assert "date" in cost_point
        assert "value" in cost_point
        assert isinstance(cost_point["date"], str)
        
        consumption_point = data["consumption_over_time"][0]
        assert "date" in consumption_point
        assert "value" in consumption_point
    
    def test_chart_data_imperial_units(self, client: TestClient, db: Session, test_user: User):
        """Test chart data with imperial unit system."""
        vehicle = self.create_test_vehicle(db, test_user)
        
        today = date.today()
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=10), 
            10000, 50.0, 75.0
        )
        self.create_test_fuel_entry(
            db, test_user, vehicle, today - timedelta(days=5), 
            10500, 48.0, 72.00
        )
        
        response = client.get("/api/statistics/chart-data?unit_system=imperial")
        assert response.status_code == 200
        
        data = response.json()
        assert len(data["cost_over_time"]) == 2
        assert len(data["consumption_over_time"]) == 2
        
        # Imperial units should show different values than metric
        # Cost should be per gallon (higher values)
        # Consumption should be MPG (different calculation)
        cost_values = [point["value"] for point in data["cost_over_time"] if point["value"]]
        if cost_values:
            # Cost per gallon should be higher than cost per liter
            assert all(value > 3.0 for value in cost_values)  # Reasonable per-gallon price
    
    def test_dashboard_statistics_parameter_validation(self, client: TestClient, test_user: User):
        """Test dashboard statistics parameter validation."""
        # Test invalid period_days
        response = client.get("/api/statistics/dashboard?period_days=0")
        assert response.status_code == 422
        
        response = client.get("/api/statistics/dashboard?period_days=400")
        assert response.status_code == 422
        
        # Test invalid unit_system
        response = client.get("/api/statistics/dashboard?unit_system=invalid")
        assert response.status_code == 422
        
        # Test valid parameters
        response = client.get("/api/statistics/dashboard?period_days=90&unit_system=metric")
        assert response.status_code == 200
    
    def test_chart_data_parameter_validation(self, client: TestClient, test_user: User):
        """Test chart data parameter validation."""
        # Test invalid period_days
        response = client.get("/api/statistics/chart-data?period_days=5")
        assert response.status_code == 422
        
        response = client.get("/api/statistics/chart-data?period_days=400")
        assert response.status_code == 422
        
        # Test valid parameters
        response = client.get("/api/statistics/chart-data?period_days=30&unit_system=imperial")
        assert response.status_code == 200