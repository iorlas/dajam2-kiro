#!/usr/bin/env python3
"""
Integration test to verify complete user workflows.

This script tests the complete fuel tracker application workflow:
1. User signup and authentication
2. Vehicle management
3. Fuel entry creation and management
4. Statistics calculation and retrieval
"""
import requests
import json
import sys
from datetime import date, timedelta


class FuelTrackerIntegrationTest:
    def __init__(self, base_url="http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
        self.user_email = "test@example.com"
        self.user_password = "password123"
        
    def test_complete_workflow(self):
        """Test complete user workflow."""
        print("🚀 Starting Fuel Tracker Integration Test")
        
        try:
            # Test 1: User signup
            print("\n1️⃣ Testing user signup...")
            self.test_user_signup()
            
            # Test 2: User signin
            print("\n2️⃣ Testing user signin...")
            self.test_user_signin()
            
            # Test 3: Vehicle management
            print("\n3️⃣ Testing vehicle management...")
            vehicle_id = self.test_vehicle_management()
            
            # Test 4: Fuel entry management
            print("\n4️⃣ Testing fuel entry management...")
            self.test_fuel_entry_management(vehicle_id)
            
            # Test 5: Statistics retrieval
            print("\n5️⃣ Testing statistics retrieval...")
            self.test_statistics_retrieval(vehicle_id)
            
            # Test 6: Cache performance
            print("\n6️⃣ Testing cache performance...")
            self.test_cache_performance(vehicle_id)
            
            print("\n✅ All integration tests passed!")
            return True
            
        except Exception as e:
            print(f"\n❌ Integration test failed: {e}")
            return False
    
    def test_user_signup(self):
        """Test user signup."""
        signup_data = {
            "email": self.user_email,
            "password": self.user_password,
            "display_name": "Test User"
        }
        
        response = self.session.post(f"{self.base_url}/api/auth/signup", json=signup_data)
        if response.status_code != 201:
            raise Exception(f"Signup failed: {response.status_code} - {response.text}")
        
        print("   ✓ User signup successful")
    
    def test_user_signin(self):
        """Test user signin."""
        signin_data = {
            "email": self.user_email,
            "password": self.user_password
        }
        
        response = self.session.post(f"{self.base_url}/api/auth/signin", json=signin_data)
        if response.status_code != 200:
            raise Exception(f"Signin failed: {response.status_code} - {response.text}")
        
        print("   ✓ User signin successful")
    
    def test_vehicle_management(self):
        """Test vehicle CRUD operations."""
        # Create vehicle
        vehicle_data = {
            "name": "Test Car",
            "make": "Toyota",
            "model": "Camry",
            "year": 2020,
            "fuel_type": "Gasoline"
        }
        
        response = self.session.post(f"{self.base_url}/api/vehicles", json=vehicle_data)
        if response.status_code != 201:
            raise Exception(f"Vehicle creation failed: {response.status_code} - {response.text}")
        
        vehicle = response.json()
        vehicle_id = vehicle["id"]
        print(f"   ✓ Vehicle created with ID: {vehicle_id}")
        
        # List vehicles
        response = self.session.get(f"{self.base_url}/api/vehicles")
        if response.status_code != 200:
            raise Exception(f"Vehicle listing failed: {response.status_code} - {response.text}")
        
        vehicles = response.json()
        if len(vehicles) != 1:
            raise Exception(f"Expected 1 vehicle, got {len(vehicles)}")
        
        print("   ✓ Vehicle listing successful")
        
        return vehicle_id
    
    def test_fuel_entry_management(self, vehicle_id):
        """Test fuel entry CRUD operations."""
        # Create multiple fuel entries
        entries_data = [
            {
                "vehicle_id": vehicle_id,
                "date": (date.today() - timedelta(days=10)).isoformat(),
                "odometer_reading": 10000,
                "station_name": "Shell Station",
                "fuel_brand": "Shell",
                "fuel_grade": "Regular",
                "quantity_liters": 40.5,
                "total_amount": 60.75,
                "notes": "First fill-up"
            },
            {
                "vehicle_id": vehicle_id,
                "date": (date.today() - timedelta(days=5)).isoformat(),
                "odometer_reading": 10500,
                "station_name": "BP Station",
                "fuel_brand": "BP",
                "fuel_grade": "Premium",
                "quantity_liters": 38.2,
                "total_amount": 65.40,
                "notes": "Second fill-up"
            },
            {
                "vehicle_id": vehicle_id,
                "date": date.today().isoformat(),
                "odometer_reading": 11000,
                "station_name": "Exxon Station",
                "fuel_brand": "Exxon",
                "fuel_grade": "Regular",
                "quantity_liters": 42.1,
                "total_amount": 63.15,
                "notes": "Latest fill-up"
            }
        ]
        
        entry_ids = []
        for i, entry_data in enumerate(entries_data):
            response = self.session.post(f"{self.base_url}/api/fuel-entries", json=entry_data)
            if response.status_code != 201:
                raise Exception(f"Fuel entry {i+1} creation failed: {response.status_code} - {response.text}")
            
            entry = response.json()
            entry_ids.append(entry["id"])
            print(f"   ✓ Fuel entry {i+1} created with ID: {entry['id']}")
        
        # List fuel entries
        response = self.session.get(f"{self.base_url}/api/fuel-entries")
        if response.status_code != 200:
            raise Exception(f"Fuel entry listing failed: {response.status_code} - {response.text}")
        
        entries_response = response.json()
        if entries_response["total"] != 3:
            raise Exception(f"Expected 3 fuel entries, got {entries_response['total']}")
        
        print("   ✓ Fuel entry listing successful")
        
        # Verify calculations are present
        for entry in entries_response["entries"]:
            if "calculations" not in entry:
                raise Exception("Fuel entry missing calculations")
            
            calculations = entry["calculations"]
            if "unit_price" not in calculations:
                raise Exception("Fuel entry missing unit price calculation")
        
        print("   ✓ Fuel entry calculations verified")
    
    def test_statistics_retrieval(self, vehicle_id):
        """Test statistics API endpoints."""
        # Test dashboard statistics
        response = self.session.get(f"{self.base_url}/api/statistics/dashboard?period_days=30")
        if response.status_code != 200:
            raise Exception(f"Dashboard statistics failed: {response.status_code} - {response.text}")
        
        stats = response.json()
        if stats["fill_up_count"] != 3:
            raise Exception(f"Expected 3 fill-ups in stats, got {stats['fill_up_count']}")
        
        print("   ✓ Dashboard statistics retrieved")
        
        # Test brand comparison
        response = self.session.get(f"{self.base_url}/api/statistics/brand-comparison")
        if response.status_code != 200:
            raise Exception(f"Brand comparison failed: {response.status_code} - {response.text}")
        
        brand_stats = response.json()
        if len(brand_stats) != 3:  # Shell, BP, Exxon
            raise Exception(f"Expected 3 brand entries, got {len(brand_stats)}")
        
        print("   ✓ Brand comparison statistics retrieved")
        
        # Test chart data
        response = self.session.get(f"{self.base_url}/api/statistics/chart-data?period_days=30")
        if response.status_code != 200:
            raise Exception(f"Chart data failed: {response.status_code} - {response.text}")
        
        chart_data = response.json()
        if len(chart_data["cost_over_time"]) != 3:
            raise Exception(f"Expected 3 cost data points, got {len(chart_data['cost_over_time'])}")
        
        print("   ✓ Chart data retrieved")
    
    def test_cache_performance(self, vehicle_id):
        """Test cache performance by making repeated requests."""
        import time
        
        # First request (cache miss)
        start_time = time.time()
        response = self.session.get(f"{self.base_url}/api/statistics/dashboard?period_days=30")
        first_request_time = time.time() - start_time
        
        if response.status_code != 200:
            raise Exception(f"Cache test request failed: {response.status_code}")
        
        # Second request (cache hit)
        start_time = time.time()
        response = self.session.get(f"{self.base_url}/api/statistics/dashboard?period_days=30")
        second_request_time = time.time() - start_time
        
        if response.status_code != 200:
            raise Exception(f"Cache test request failed: {response.status_code}")
        
        print(f"   ✓ First request: {first_request_time:.3f}s, Second request: {second_request_time:.3f}s")
        
        # Check cache stats
        response = self.session.get(f"{self.base_url}/cache-stats")
        if response.status_code == 200:
            cache_stats = response.json()
            print(f"   ✓ Cache entries: {cache_stats.get('entries', 0)}")


def main():
    """Run integration tests."""
    test = FuelTrackerIntegrationTest()
    
    # Check if backend is running
    try:
        response = requests.get(f"{test.base_url}/health", timeout=5)
        if response.status_code != 200:
            print("❌ Backend is not running or not healthy")
            sys.exit(1)
    except requests.exceptions.RequestException:
        print("❌ Cannot connect to backend. Make sure it's running on http://localhost:8000")
        sys.exit(1)
    
    # Run tests
    success = test.test_complete_workflow()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()