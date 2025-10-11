# Database Setup and Management

This directory contains the database configuration and utilities for the Fuel Tracker application.

## Files

- `connection.py` - Database connection configuration and session management
- `init_db.py` - Database initialization utilities for development

## Database Schema

The application uses the following tables:

### Users
- User account information and preferences
- Authentication credentials
- Display preferences (currency, units, timezone)

### Vehicles
- Vehicle information linked to users
- Make, model, year, fuel type
- One-to-many relationship with fuel entries

### Fuel Entries
- Individual fuel fill-up records
- Odometer readings, fuel quantities, costs
- Station and fuel brand information
- Linked to users and vehicles

### Auth Sessions
- Active user sessions for authentication
- Session IDs and expiration times

### Auth Events
- Audit log for authentication events
- Login/logout tracking with IP and user agent

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Initialize Database (Development)
```bash
# Using Alembic (recommended)
alembic upgrade head

# Or using the init script
python app/database/init_db.py
```

### 3. Create New Migration
```bash
alembic revision --autogenerate -m "Description of changes"
```

### 4. Apply Migrations
```bash
alembic upgrade head
```

### 5. Check Migration Status
```bash
alembic current
alembic history
```

## Database Configuration

The database URL is configured via environment variable:
- `DATABASE_URL` - defaults to `sqlite:///./fuel_tracker.db`

For production, set this to a PostgreSQL connection string:
```bash
export DATABASE_URL="postgresql://user:password@localhost/fuel_tracker"
```

## Development Notes

- SQLite is used for development (file-based database)
- PostgreSQL is recommended for production
- All models include created_at and updated_at timestamps
- Foreign key constraints are enforced with CASCADE deletes where appropriate
- Indexes are created for common query patterns