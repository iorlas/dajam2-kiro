# Fuel Tracker

A local-first web application for tracking fuel consumption and costs across multiple vehicles.

## Features

- Multi-vehicle fuel tracking
- Comprehensive statistics and analytics
- Rolling averages and trend analysis
- Brand and grade comparisons
- Responsive design for desktop and mobile
- Local data storage with SQLite
- No external service dependencies

## Technology Stack

### Frontend
- **ViteJS** - Build tool and development server
- **React** - UI framework
- **TypeScript** - Type safety
- **TailwindCSS** - Utility-first CSS framework
- **React Router** - Client-side routing

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Database ORM
- **SQLite** - Local database storage
- **Alembic** - Database migrations
- **bcrypt** - Password hashing

## Development Setup

### Prerequisites
- Node.js 18+ and npm
- Python 3.11+
- Docker and Docker Compose (optional)

### Local Development

#### Option 1: Docker Compose (Recommended)

1. Clone the repository
2. Start the development environment:
   ```bash
   docker-compose up --build
   ```
3. Access the application:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

#### Option 2: Manual Setup

**Backend Setup:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

**Quick Start (after initial setup):**
```bash
# Backend
cd backend && source activate.sh
uvicorn main:app --reload

# Frontend (in another terminal)
cd frontend
npm run dev
```

**Frontend Setup:**
```bash
cd frontend
npm install
npm run dev
```

### Available Commands

**Frontend:**
```bash
npm run dev          # Start development server
npm run build        # Build for production
npm run preview      # Preview production build
npm run lint         # Run ESLint
npm run type-check   # TypeScript type checking
```

**Backend:**
```bash
uvicorn main:app --reload    # Start development server
python -m pytest            # Run tests
python -m pytest --cov      # Run tests with coverage
alembic upgrade head         # Run database migrations
alembic revision --autogenerate -m "description"  # Create new migration
```

## Project Structure

```
fuel-tracker/
├── frontend/              # ViteJS React application
│   ├── src/
│   │   ├── components/    # Reusable UI components
│   │   ├── pages/        # Route-specific components
│   │   ├── utils/        # Helper functions
│   │   ├── types/        # TypeScript type definitions
│   │   ├── api/          # API client functions
│   │   └── styles/       # TailwindCSS customizations
│   └── tests/            # Frontend tests
├── backend/              # FastAPI application
│   ├── app/
│   │   ├── api/          # API route handlers
│   │   ├── core/         # Business logic and calculations
│   │   ├── models/       # Data models (SQLAlchemy)
│   │   ├── database/     # Database connection and migrations
│   │   └── tests/        # Backend tests
│   ├── alembic/          # Database migration files
│   └── requirements.txt  # Python dependencies
└── docker-compose.yml    # Development environment
```

## Database

The application uses SQLite for local data storage. Database migrations are managed with Alembic.

To create a new migration:
```bash
cd backend
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

## Testing

**Backend Tests:**
```bash
cd backend
python -m pytest
python -m pytest --cov  # With coverage report
```

**Frontend Tests:**
```bash
cd frontend
npm test
```

## Contributing

1. Follow the existing code style and conventions
2. Write tests for new functionality
3. Ensure all tests pass before submitting changes
4. Update documentation as needed

## License

This project is for personal use and learning purposes.