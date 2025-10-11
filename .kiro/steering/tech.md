---
inclusion: always
---

# Technology Stack & Development Guidelines

## Core Technologies

### Frontend Stack
- **ViteJS** - Build tool and development server (use `npm run dev` for development)
- **TailwindCSS** - Utility-first CSS framework (prefer utility classes over custom CSS)
- **TypeScript** - Mandatory for type safety (always define interfaces for API responses)
- **React** - Component-based UI library

### Backend Stack
- **Python 3.11+** - Programming language
- **FastAPI** - Web framework for APIs (use async/await patterns)
- **SQLAlchemy** - ORM for database operations
- **SQLite** - Development and testing database
- **PostgreSQL** - Production database (via Docker Compose with psycopg3)
- **Alembic** - Database migrations

## Architecture Rules

### Code Organization
- **Separation of concerns** - Keep business logic in `backend/app/core/`
- **API-first design** - All frontend data comes through REST endpoints
- **Type safety** - Use TypeScript interfaces that match Python Pydantic models
- **Local-first** - No external API calls or 3rd party services

### Testing Requirements
- **All calculations must have tests** - Use pytest for backend, focus on `core/` modules
- **Test with SQLite** - Tests should not require PostgreSQL
- **Coverage targets** - Aim for >90% coverage on business logic

### Database Patterns
- Use SQLAlchemy models in `backend/app/models/`
- Create migrations with Alembic for schema changes
- Design for both SQLite (dev/test) and PostgreSQL (production)

## Forbidden Features
- Email sending capabilities
- Password reset functionality  
- User management systems
- External API integrations
- Deployment configurations

## Development Commands

### Frontend (from `frontend/` directory)
```bash
npm run dev          # Development server (http://localhost:5173)
npm run build        # Production build
npm run type-check   # TypeScript validation
npm run lint         # ESLint checking
```

### Backend (from `backend/` directory)
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000  # Development server
python -m pytest --cov=app                            # Run tests with coverage
alembic upgrade head                                   # Apply database migrations
```

### Full Stack (from project root)
```bash
docker-compose up -d  # Start PostgreSQL and services
```

## Code Style Guidelines

### Python (Backend)
- Use `snake_case` for functions, variables, and file names
- Use `PascalCase` for class names
- Follow PEP 8 formatting
- Use type hints for all function parameters and returns
- Prefer async/await for I/O operations

### TypeScript (Frontend)
- Use `camelCase` for variables and functions
- Use `PascalCase` for components and interfaces
- Use `kebab-case` for file names
- Define strict interfaces for all API data
- Prefer functional components with hooks

### File Naming
- Frontend components: `ComponentName.tsx`
- Backend modules: `module_name.py`
- API routes: `/api/resource-name`
- Test files: `test_module_name.py`

## Dependency Management
- **Frontend**: Lock versions in `package-lock.json`, keep dependencies minimal
- **Backend**: Pin versions in `requirements.txt`, use virtual environments
- **Security**: Regular dependency updates, avoid packages with known vulnerabilities
- **Justification**: Every dependency must solve a specific problem