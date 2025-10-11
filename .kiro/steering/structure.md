# Project Structure

This workspace follows standard project organization patterns. Structure should be adapted based on the chosen technology stack.

## General Principles
- Keep related files together
- Separate concerns (business logic, UI, data, tests)
- Use consistent naming conventions
- Maintain clear separation between source and build artifacts

## Common Structure Patterns

### Web Applications
```
src/
  components/     # Reusable UI components
  pages/         # Route-specific components
  utils/         # Helper functions
  types/         # Type definitions
  api/           # API integration
tests/           # Test files
public/          # Static assets
docs/            # Documentation
```

### Backend Services
```
src/
  controllers/   # Request handlers
  services/      # Business logic
  models/        # Data models
  middleware/    # Request middleware
  config/        # Configuration
tests/           # Test files
migrations/      # Database migrations
```

## File Naming
- Use kebab-case for files and folders
- Use PascalCase for component files
- Include file type in name when helpful (user.model.js, auth.service.js)
- Keep names descriptive but concise

## Configuration Files
- Keep config files in project root
- Use environment-specific configs when needed
- Document configuration options