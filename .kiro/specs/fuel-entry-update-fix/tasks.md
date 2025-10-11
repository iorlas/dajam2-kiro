# Implementation Plan

- [x] 1. Fix fuel entry update validation error
  - [x] 1.1 Create change detection utility function
    - Write utility function to compare original and current form values
    - Handle type conversions between form strings and API types
    - Return object with only changed fields for API submission
    - _Requirements: 1.1, 1.2, 3.1, 3.2_

  - [x] 1.2 Modify FuelEntryForm component for change tracking
    - Store original entry data when form is initialized for editing
    - Integrate change detection utility in handleSubmit function
    - Create minimal update payload with only changed fields
    - _Requirements: 2.1, 2.2, 1.3, 2.3_

  - [x] 1.3 Test the fuel entry update fix
    - Test updating fuel entry with the same data that was failing
    - Verify validation error no longer occurs
    - Test various update scenarios (single field, multiple fields, no changes)
    - _Requirements: 1.1, 1.4, 2.2, 2.3_

- [x] 2. Migrate from SQLite to PostgreSQL
  - [x] 2.1 Set up PostgreSQL database configuration
    - Install psycopg3 dependency in backend requirements
    - Update database connection configuration to support both SQLite (tests) and PostgreSQL (docker-compose)
    - Create environment variables for PostgreSQL connection
    - _Requirements: 4.1, 4.3_

  - [x] 2.2 Create data migration script
    - Write script to export all data from existing SQLite database
    - Create PostgreSQL database schema using existing SQLAlchemy models
    - Import exported data into PostgreSQL with data integrity validation
    - _Requirements: 4.2, 4.3_

  - [x] 2.3 Update Docker Compose configuration
    - Add PostgreSQL service to docker-compose.yml
    - Configure environment variables for PostgreSQL connection
    - Test application functionality with PostgreSQL backend via Docker Compose
    - _Requirements: 4.1, 4.3, 4.4_

- [x] 3. Add legal compliance pages
  - [x] 3.1 Create Terms of Service and Privacy Policy components
    - Create TermsOfService component with template content
    - Create PrivacyPolicy component with template content
    - Ensure pages are accessible and properly structured
    - _Requirements: 5.1, 5.4_

  - [x] 3.2 Add routing and navigation
    - Add routes for `/terms-of-service` and `/privacy-policy`
    - Update footer component to include links to legal pages
    - Ensure legal page links are visible on all pages
    - _Requirements: 5.2, 5.3_

- [x] 4. Improve dashboard period selection
  - [x] 4.1 Enhance PeriodSelector component
    - Add quick toggle buttons for 30 days, 90 days, Year-to-Date
    - Implement custom date range selection
    - Set default period to last 30 days
    - _Requirements: 6.1, 6.2, 6.4_

  - [x] 4.2 Update dashboard integration
    - Integrate enhanced period selector into dashboard
    - Ensure statistics update immediately when period changes
    - Test all period options with dashboard data
    - _Requirements: 6.3, 6.1_