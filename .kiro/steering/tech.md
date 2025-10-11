# Technology Stack

## Frontend
- **ViteJS** - Build tool and development server
- **TailwindCSS** - Utility-first CSS framework
- **TypeScript** - Type safety and better developer experience

## Backend
- **Python** - Programming language
- **FastAPI** - Modern, fast web framework for building APIs
- **SQLite** - Initial database (migrate to PostgreSQL later)
- **PostgreSQL** - Production database (future migration)

## Architecture Principles
- **Local-first** - No 3rd party service integrations
- **Simple code** - Prioritize readability and maintainability
- **UX-focused** - Care about user experience
- **Test calculations** - All business logic must have tests
- **No deployment** - Application runs locally

## Excluded Features
- Email sending
- Password resets
- User management systems
- 3rd party integrations (ask before adding any)

## Common Build Commands

### Frontend (ViteJS)
```bash
npm run dev          # Start development server
npm run build        # Build for production
npm run preview      # Preview production build
npm run lint         # Run ESLint
npm run type-check   # TypeScript type checking
```

### Backend (FastAPI)
```bash
uvicorn main:app --reload    # Start development server
python -m pytest            # Run tests
python -m pytest --cov      # Run tests with coverage
pip install -r requirements.txt  # Install dependencies
```

## Dependencies Management
- Frontend: Use package.json and package-lock.json
- Backend: Use requirements.txt and virtual environments
- Keep dependencies minimal and well-justified
- Regular security updates