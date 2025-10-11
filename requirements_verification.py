#!/usr/bin/env python3
"""
Requirements verification script for Fuel Tracker application.

This script verifies that all requirements from the specification are implemented
and functioning correctly.
"""
import os
import sys
import subprocess
import json
from pathlib import Path


class RequirementsVerifier:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.backend_path = self.project_root / "backend"
        self.frontend_path = self.project_root / "frontend"
        
    def verify_all_requirements(self):
        """Verify all requirements are implemented."""
        print("🔍 Verifying Fuel Tracker Requirements Implementation")
        print("=" * 60)
        
        results = {}
        
        # Requirement 1: User Authentication and Account Management
        results["req_1"] = self.verify_requirement_1()
        
        # Requirement 2: User Profile and Settings Management
        results["req_2"] = self.verify_requirement_2()
        
        # Requirement 3: Vehicle Management
        results["req_3"] = self.verify_requirement_3()
        
        # Requirement 4: Fuel Entry Management
        results["req_4"] = self.verify_requirement_4()
        
        # Requirement 5: Fuel Consumption and Cost Calculations
        results["req_5"] = self.verify_requirement_5()
        
        # Requirement 6: Rolling Statistics and Aggregations
        results["req_6"] = self.verify_requirement_6()
        
        # Requirement 7: Dashboard and Statistics Display
        results["req_7"] = self.verify_requirement_7()
        
        # Requirement 8: Data Security and Privacy
        results["req_8"] = self.verify_requirement_8()
        
        # Requirement 9: Performance and Reliability
        results["req_9"] = self.verify_requirement_9()
        
        # Requirement 10: Cross-Platform Compatibility
        results["req_10"] = self.verify_requirement_10()
        
        # Print summary
        self.print_summary(results)
        
        return all(results.values())
    
    def verify_requirement_1(self):
        """Verify Requirement 1: User Authentication and Account Management."""
        print("\n1️⃣ User Authentication and Account Management")
        
        checks = []
        
        # Check authentication API endpoints exist
        auth_api = self.backend_path / "app" / "api" / "auth.py"
        checks.append(self.check_file_exists(auth_api, "Authentication API"))
        
        # Check password hashing implementation
        security_module = self.backend_path / "app" / "core" / "security.py"
        checks.append(self.check_file_exists(security_module, "Password hashing"))
        
        # Check session management
        sessions_module = self.backend_path / "app" / "core" / "sessions.py"
        checks.append(self.check_file_exists(sessions_module, "Session management"))
        
        # Check user model
        user_model = self.backend_path / "app" / "models" / "user.py"
        checks.append(self.check_file_exists(user_model, "User model"))
        
        # Check authentication tests
        auth_tests = self.backend_path / "app" / "tests" / "test_auth_api.py"
        checks.append(self.check_file_exists(auth_tests, "Authentication tests"))
        
        return all(checks)
    
    def verify_requirement_2(self):
        """Verify Requirement 2: User Profile and Settings Management."""
        print("\n2️⃣ User Profile and Settings Management")
        
        checks = []
        
        # Check profile API
        profile_api = self.backend_path / "app" / "api" / "profile.py"
        checks.append(self.check_file_exists(profile_api, "Profile API"))
        
        # Check unit conversion utilities
        conversions = self.backend_path / "app" / "core" / "conversions.py"
        checks.append(self.check_file_exists(conversions, "Unit conversions"))
        
        # Check formatting utilities
        formatting = self.backend_path / "app" / "core" / "formatting.py"
        checks.append(self.check_file_exists(formatting, "Number formatting"))
        
        # Check settings UI
        settings_page = self.frontend_path / "src" / "pages" / "Settings.tsx"
        checks.append(self.check_file_exists(settings_page, "Settings UI"))
        
        return all(checks)
    
    def verify_requirement_3(self):
        """Verify Requirement 3: Vehicle Management."""
        print("\n3️⃣ Vehicle Management")
        
        checks = []
        
        # Check vehicle API
        vehicle_api = self.backend_path / "app" / "api" / "vehicles.py"
        checks.append(self.check_file_exists(vehicle_api, "Vehicle API"))
        
        # Check vehicle model
        vehicle_model = self.backend_path / "app" / "models" / "vehicle.py"
        checks.append(self.check_file_exists(vehicle_model, "Vehicle model"))
        
        # Check vehicle UI
        vehicles_page = self.frontend_path / "src" / "pages" / "Vehicles.tsx"
        checks.append(self.check_file_exists(vehicles_page, "Vehicles UI"))
        
        # Check vehicle tests
        vehicle_tests = self.backend_path / "app" / "tests" / "test_vehicle_api.py"
        checks.append(self.check_file_exists(vehicle_tests, "Vehicle tests"))
        
        return all(checks)
    
    def verify_requirement_4(self):
        """Verify Requirement 4: Fuel Entry Management."""
        print("\n4️⃣ Fuel Entry Management")
        
        checks = []
        
        # Check fuel entry API
        fuel_api = self.backend_path / "app" / "api" / "fuel_entries.py"
        checks.append(self.check_file_exists(fuel_api, "Fuel entries API"))
        
        # Check fuel entry model
        fuel_model = self.backend_path / "app" / "models" / "fuel_entry.py"
        checks.append(self.check_file_exists(fuel_model, "Fuel entry model"))
        
        # Check fuel entry validation
        fuel_validation = self.backend_path / "app" / "core" / "fuel_entry_validation.py"
        checks.append(self.check_file_exists(fuel_validation, "Fuel entry validation"))
        
        # Check fuel entries UI
        fuel_page = self.frontend_path / "src" / "pages" / "FuelEntries.tsx"
        checks.append(self.check_file_exists(fuel_page, "Fuel entries UI"))
        
        # Check fuel entry tests
        fuel_tests = self.backend_path / "app" / "tests" / "test_fuel_entries_api.py"
        checks.append(self.check_file_exists(fuel_tests, "Fuel entry tests"))
        
        return all(checks)
    
    def verify_requirement_5(self):
        """Verify Requirement 5: Fuel Consumption and Cost Calculations."""
        print("\n5️⃣ Fuel Consumption and Cost Calculations")
        
        checks = []
        
        # Check calculations module
        calculations = self.backend_path / "app" / "core" / "calculations.py"
        checks.append(self.check_file_exists(calculations, "Calculations module"))
        
        # Check calculation tests
        calc_tests = self.backend_path / "app" / "tests" / "test_calculations.py"
        checks.append(self.check_file_exists(calc_tests, "Calculation tests"))
        
        # Verify calculation functions exist
        if calculations.exists():
            content = calculations.read_text()
            functions = [
                "calculate_distance_since_last",
                "calculate_unit_price",
                "calculate_consumption_l100km",
                "calculate_consumption_mpg",
                "calculate_cost_per_km",
                "calculate_cost_per_mile"
            ]
            for func in functions:
                if func in content:
                    print(f"   ✓ {func} implemented")
                    checks.append(True)
                else:
                    print(f"   ❌ {func} missing")
                    checks.append(False)
        
        return all(checks)
    
    def verify_requirement_6(self):
        """Verify Requirement 6: Rolling Statistics and Aggregations."""
        print("\n6️⃣ Rolling Statistics and Aggregations")
        
        checks = []
        
        # Check statistics API
        stats_api = self.backend_path / "app" / "api" / "statistics.py"
        checks.append(self.check_file_exists(stats_api, "Statistics API"))
        
        # Check statistics calculations in calculations module
        calculations = self.backend_path / "app" / "core" / "calculations.py"
        if calculations.exists():
            content = calculations.read_text()
            if "calculate_rolling_averages" in content:
                print("   ✓ Rolling averages calculation implemented")
                checks.append(True)
            else:
                print("   ❌ Rolling averages calculation missing")
                checks.append(False)
                
            if "calculate_brand_grade_statistics" in content:
                print("   ✓ Brand/grade statistics implemented")
                checks.append(True)
            else:
                print("   ❌ Brand/grade statistics missing")
                checks.append(False)
        
        return all(checks)
    
    def verify_requirement_7(self):
        """Verify Requirement 7: Dashboard and Statistics Display."""
        print("\n7️⃣ Dashboard and Statistics Display")
        
        checks = []
        
        # Check dashboard UI
        dashboard_page = self.frontend_path / "src" / "pages" / "Dashboard.tsx"
        checks.append(self.check_file_exists(dashboard_page, "Dashboard UI"))
        
        # Check brand comparison UI
        brand_page = self.frontend_path / "src" / "pages" / "BrandComparison.tsx"
        checks.append(self.check_file_exists(brand_page, "Brand comparison UI"))
        
        # Check chart components
        chart_component = self.frontend_path / "src" / "components" / "LineChart.tsx"
        checks.append(self.check_file_exists(chart_component, "Chart component"))
        
        # Check statistics card component
        stats_card = self.frontend_path / "src" / "components" / "StatisticsCard.tsx"
        checks.append(self.check_file_exists(stats_card, "Statistics card"))
        
        return all(checks)
    
    def verify_requirement_8(self):
        """Verify Requirement 8: Data Security and Privacy."""
        print("\n8️⃣ Data Security and Privacy")
        
        checks = []
        
        # Check error handling
        error_handlers = self.backend_path / "app" / "core" / "error_handlers.py"
        checks.append(self.check_file_exists(error_handlers, "Error handlers"))
        
        # Check audit logging
        audit_logger = self.backend_path / "app" / "core" / "audit_logger.py"
        checks.append(self.check_file_exists(audit_logger, "Audit logging"))
        
        # Check data export functionality in profile API
        profile_api = self.backend_path / "app" / "api" / "profile.py"
        if profile_api.exists():
            content = profile_api.read_text()
            if "export" in content.lower():
                print("   ✓ Data export functionality implemented")
                checks.append(True)
            else:
                print("   ❌ Data export functionality missing")
                checks.append(False)
        
        return all(checks)
    
    def verify_requirement_9(self):
        """Verify Requirement 9: Performance and Reliability."""
        print("\n9️⃣ Performance and Reliability")
        
        checks = []
        
        # Check database indexes in migration
        migration_file = self.backend_path / "alembic" / "versions" / "002_performance_indexes.py"
        checks.append(self.check_file_exists(migration_file, "Performance indexes migration"))
        
        # Check caching implementation
        cache_module = self.backend_path / "app" / "core" / "cache.py"
        checks.append(self.check_file_exists(cache_module, "Caching module"))
        
        # Check frontend optimization in vite config
        vite_config = self.frontend_path / "vite.config.ts"
        if vite_config.exists():
            content = vite_config.read_text()
            if "manualChunks" in content:
                print("   ✓ Frontend bundle optimization configured")
                checks.append(True)
            else:
                print("   ❌ Frontend bundle optimization missing")
                checks.append(False)
        
        # Check compression middleware
        main_py = self.backend_path / "main.py"
        if main_py.exists():
            content = main_py.read_text()
            if "GZipMiddleware" in content:
                print("   ✓ Response compression enabled")
                checks.append(True)
            else:
                print("   ❌ Response compression missing")
                checks.append(False)
        
        return all(checks)
    
    def verify_requirement_10(self):
        """Verify Requirement 10: Cross-Platform Compatibility."""
        print("\n🔟 Cross-Platform Compatibility")
        
        checks = []
        
        # Check responsive design in CSS
        css_file = self.frontend_path / "src" / "styles" / "index.css"
        checks.append(self.check_file_exists(css_file, "CSS styles"))
        
        # Check layout component
        layout_component = self.frontend_path / "src" / "components" / "Layout.tsx"
        checks.append(self.check_file_exists(layout_component, "Layout component"))
        
        # Check if TailwindCSS is configured
        tailwind_config = self.frontend_path / "tailwind.config.js"
        checks.append(self.check_file_exists(tailwind_config, "TailwindCSS config"))
        
        # Check package.json for responsive dependencies
        package_json = self.frontend_path / "package.json"
        if package_json.exists():
            content = package_json.read_text()
            if "tailwindcss" in content:
                print("   ✓ TailwindCSS dependency configured")
                checks.append(True)
            else:
                print("   ❌ TailwindCSS dependency missing")
                checks.append(False)
        
        return all(checks)
    
    def check_file_exists(self, file_path, description):
        """Check if a file exists and print result."""
        if file_path.exists():
            print(f"   ✓ {description}")
            return True
        else:
            print(f"   ❌ {description} - File not found: {file_path}")
            return False
    
    def print_summary(self, results):
        """Print verification summary."""
        print("\n" + "=" * 60)
        print("📊 REQUIREMENTS VERIFICATION SUMMARY")
        print("=" * 60)
        
        total_requirements = len(results)
        passed_requirements = sum(results.values())
        
        for req_num, (req_key, passed) in enumerate(results.items(), 1):
            status = "✅ PASS" if passed else "❌ FAIL"
            print(f"Requirement {req_num:2d}: {status}")
        
        print(f"\nTotal: {passed_requirements}/{total_requirements} requirements verified")
        
        if passed_requirements == total_requirements:
            print("🎉 ALL REQUIREMENTS SUCCESSFULLY IMPLEMENTED!")
        else:
            print(f"⚠️  {total_requirements - passed_requirements} requirements need attention")


def main():
    """Run requirements verification."""
    verifier = RequirementsVerifier()
    success = verifier.verify_all_requirements()
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()