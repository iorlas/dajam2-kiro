# Design Document

## Overview

The Fuel Tracker is a local-first web application built with a ViteJS + TailwindCSS + TypeScript frontend and FastAPI + SQLite backend. The application follows a clean architecture pattern with clear separation between presentation, business logic, and data layers. The system is designed to be simple, maintainable, and focused on providing excellent user experience for fuel consumption tracking and analysis.

## Architecture

### High-Level Architecture

```mermaid
graph TB
    subgraph "Frontend (ViteJS + TypeScript)"
        UI[UI Components]
        API_CLIENT[API Client]
        STORE[State Management]
    end
    
    subgraph "Backend (FastAPI + Python)"
        ROUTES[API Routes]
        SERVICES[Business Logic]
        MODELS[Data Models]
    end
    
    subgraph "Data Layer"
        DB[(SQLite Database)]
    end
    
    UI --> API_CLIENT
    API_CLIENT --> ROUTES
    ROUTES --> SERVICES
    SERVICES --> MODELS
    MODELS --> DB
```

### Technology Stack

- **Frontend**: ViteJS, TailwindCSS, TypeScript
- **Backend**: FastAPI, SQLAlchemy, SQLite (with PostgreSQL migration path)
- **Authentication**: Session-based with HTTP-only cookies
- **Testing**: pytest for backend, Vitest for frontend
- **Development**: Local development environment, no deployment required

## Components and Interfaces

### Frontend Components

#### Core UI Components
- `Layout`: Main application layout with navigation
- `Dashboard`: Overview dashboard with statistics cards and charts
- `VehicleManager`: Vehicle CRUD operations
- `FuelEntryForm`: Add/edit fuel entries
- `FuelHistory`: Paginated list of fuel entries with filters
- `Statistics`: Brand/grade comparison tables and charts
- `Settings`: User profile and preferences
- `AuthForms`: Sign up/sign in components

#### Utility Components
- `Chart`: Reusable chart component for line charts
- `StatCard`: Reusable statistics display card
- `FilterBar`: Reusable filter controls
- `Pagination`: Reusable pagination component
- `UnitConverter`: Utility for metric/imperial conversions

### Backend API Structure

#### Authentication Endpoints
```
POST /api/auth/signup
POST /api/auth/signin  
POST /api/auth/signout
GET  /api/auth/me
```

#### Vehicle Management
```
GET    /api/vehicles
POST   /api/vehicles
GET    /api/vehicles/{id}
PUT    /api/vehicles/{id}
DELETE /api/vehicles/{id}
```

#### Fuel Entry Management
```
GET    /api/fuel-entries
POST   /api/fuel-entries
GET    /api/fuel-entries/{id}
PUT    /api/fuel-entries/{id}
DELETE /api/fuel-entries/{id}
```

#### Statistics and Analytics
```
GET /api/statistics/dashboard?vehicle_id={id}&period={period}
GET /api/statistics/brand-comparison?vehicle_id={id}
GET /api/statistics/rolling-averages?vehicle_id={id}&days={days}
```

#### User Profile
```
GET /api/profile
PUT /api/profile
DELETE /api/profile
GET /api/profile/export
```

## Data Models

### Database Schema

#### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    display_name VARCHAR(100),
    preferred_currency VARCHAR(3) DEFAULT 'USD',
    preferred_distance_unit VARCHAR(2) DEFAULT 'km',
    preferred_volume_unit VARCHAR(3) DEFAULT 'L',
    timezone VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Vehicles Table
```sql
CREATE TABLE vehicles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    name VARCHAR(100) NOT NULL,
    make VARCHAR(50),
    model VARCHAR(50),
    year INTEGER,
    fuel_type VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

#### Fuel Entries Table
```sql
CREATE TABLE fuel_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    vehicle_id INTEGER NOT NULL,
    date DATE NOT NULL,
    odometer_reading INTEGER NOT NULL,
    station_name VARCHAR(100) NOT NULL,
    fuel_brand VARCHAR(50) NOT NULL,
    fuel_grade VARCHAR(30) NOT NULL,
    quantity_liters DECIMAL(8,3) NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE CASCADE
);
```

#### Auth Sessions Table
```sql
CREATE TABLE auth_sessions (
    id VARCHAR(255) PRIMARY KEY,
    user_id INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

#### Auth Events Log Table
```sql
CREATE TABLE auth_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    event_type VARCHAR(50) NOT NULL,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);
```

### TypeScript Interfaces

#### Core Data Types
```typescript
interface User {
  id: number;
  email: string;
  displayName?: string;
  preferredCurrency: string;
  preferredDistanceUnit: 'km' | 'mi';
  preferredVolumeUnit: 'L' | 'gal';
  timezone?: string;
}

interface Vehicle {
  id: number;
  userId: number;
  name: string;
  make?: string;
  model?: string;
  year?: number;
  fuelType?: string;
}

interface FuelEntry {
  id: number;
  userId: number;
  vehicleId: number;
  date: string;
  odometerReading: number;
  stationName: string;
  fuelBrand: string;
  fuelGrade: string;
  quantityLiters: number;
  totalAmount: number;
  notes?: string;
}

interface CalculatedMetrics {
  distanceSinceLast?: number;
  unitPrice: number;
  consumptionL100km?: number;
  consumptionMPG?: number;
  costPerKm?: number;
  costPerMile?: number;
}

interface DashboardStats {
  rollingAverages: {
    costPerLiter: number;
    consumption: number;
    distancePerDay: number;
    costPerKm: number;
    totalSpend: number;
    totalDistance: number;
  };
  chartData: {
    costOverTime: Array<{date: string, value: number}>;
    consumptionOverTime: Array<{date: string, value: number}>;
  };
}
```

## Error Handling

### Frontend Error Handling
- Global error boundary for React components
- API error interceptors with user-friendly messages
- Form validation with inline error display
- Loading states and error states for all async operations
- Retry mechanisms for failed API calls

### Backend Error Handling
- Custom exception classes for different error types
- Global exception handler with correlation IDs
- Input validation with detailed error messages
- Database constraint violation handling
- Authentication and authorization error responses

### Error Response Format
```typescript
interface ErrorResponse {
  error: {
    code: string;
    message: string;
    details?: any;
    correlationId: string;
  };
}
```

## Testing Strategy

### Backend Testing
- **Unit Tests**: Test all calculation functions, data models, and business logic
- **Integration Tests**: Test API endpoints with database interactions
- **Test Coverage**: Minimum 90% coverage for calculation functions
- **Test Data**: Use factories and fixtures for consistent test data
- **Database Testing**: Use in-memory SQLite for fast test execution

### Frontend Testing
- **Component Tests**: Test UI components in isolation
- **Integration Tests**: Test user flows and API interactions
- **Unit Tests**: Test utility functions and calculations
- **E2E Tests**: Test critical user journeys (optional, marked with *)

### Key Test Scenarios
1. **Calculation Accuracy**: All fuel efficiency and cost calculations
2. **Data Integrity**: Odometer validation and entry ordering
3. **Unit Conversions**: Metric to imperial conversions
4. **Authentication**: Session management and data isolation
5. **Statistics**: Rolling averages and aggregations
6. **Edge Cases**: Empty data sets, single entries, data deletion

### Test Organization
```
backend/
  tests/
    unit/
      test_calculations.py
      test_models.py
      test_services.py
    integration/
      test_api_endpoints.py
      test_database.py
    fixtures/
      test_data.py

frontend/
  tests/
    components/
      Dashboard.test.tsx
      FuelEntryForm.test.tsx
    utils/
      calculations.test.ts
      conversions.test.ts
    integration/
      api-client.test.ts
```

## Security Considerations

### Authentication Security
- Password hashing using bcrypt with salt rounds
- Session tokens stored as HTTP-only, Secure cookies
- CSRF protection for state-changing operations
- Session expiration and cleanup

### Data Protection
- SQL injection prevention through parameterized queries
- Input sanitization and validation
- User data isolation at query level
- Audit logging for authentication events

### Privacy Compliance
- Minimal data collection (email only for PII)
- Data export functionality for GDPR compliance
- Hard delete capability for account removal
- No external service integrations to prevent data leaks

## Performance Optimization

### Database Performance
- Indexes on frequently queried columns (user_id, vehicle_id, date)
- Efficient pagination using LIMIT/OFFSET
- Query optimization for statistics calculations
- Connection pooling for database access

### Frontend Performance
- Code splitting for route-based chunks
- Lazy loading of non-critical components
- Memoization of expensive calculations
- Efficient state management to minimize re-renders

### Caching Strategy
- Browser caching for static assets
- API response caching for statistics (short TTL)
- Computed metrics caching to avoid recalculation
- Local storage for user preferences

## Deployment and Development

### Local Development Setup
- Docker Compose for consistent development environment
- Hot reload for both frontend and backend
- Database migrations on startup
- Seed data for development testing

### Build Process
- Frontend: Vite build with TypeScript compilation
- Backend: Python package with dependency management
- Database: SQLAlchemy migrations with version control
- Testing: Automated test execution in CI/CD pipeline

### Configuration Management
- Environment-based configuration
- Secure defaults for production readiness
- Configurable logging levels
- Database connection string management