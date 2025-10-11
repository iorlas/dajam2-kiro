# Project Structure

ViteJS + TailwindCSS frontend with FastAPI backend structure.

## Project Layout
```
frontend/              # ViteJS application
  src/
    components/        # Reusable UI components
    pages/            # Route-specific components  
    utils/            # Helper functions
    types/            # TypeScript type definitions
    api/              # API client functions
    styles/           # TailwindCSS customizations
  public/             # Static assets
  tests/              # Frontend tests
  
backend/              # FastAPI application
  app/
    api/              # API route handlers
    core/             # Business logic and calculations
    models/           # Data models (SQLAlchemy)
    database/         # Database connection and migrations
    tests/            # Backend tests (especially calculations)
  requirements.txt    # Python dependencies
  
docs/                 # Project documentation
README.md            # Setup and development instructions
```

## File Naming Conventions
- **Frontend**: Use kebab-case for files, PascalCase for components
- **Backend**: Use snake_case for Python files and functions
- **Components**: Descriptive names (UserProfile.tsx, CalculationForm.tsx)
- **API routes**: RESTful naming (/api/calculations, /api/data)

## Code Organization Principles
- Separate UI components from business logic
- Keep calculations in testable backend modules
- Use TypeScript interfaces for API contracts
- Group related functionality together
- Maintain clear frontend/backend boundaries

## Database Structure
- Start with SQLite for development
- Design for easy PostgreSQL migration
- Use SQLAlchemy models for database abstraction
- Keep migrations in version control