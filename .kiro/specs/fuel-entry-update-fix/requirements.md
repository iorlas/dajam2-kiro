# Requirements Document

## Introduction

This specification addresses multiple critical improvements to the fuel tracker application including bug fixes, infrastructure upgrades, compliance requirements, and user experience enhancements. The primary issues include a fuel entry update validation error, the need to migrate from SQLite to PostgreSQL for production readiness, missing legal compliance pages, and dashboard usability improvements.

## Requirements

### Requirement 1

**User Story:** As a user, I want to edit existing fuel entries without encountering validation errors, so that I can correct mistakes or update information in my fuel tracking records.

#### Acceptance Criteria

1. WHEN a user submits an edit form for a fuel entry THEN the system SHALL only send fields that have actually been modified to the backend
2. WHEN a user edits a fuel entry without changing the date field THEN the system SHALL NOT include the date field in the update request
3. WHEN a user edits a fuel entry and changes only specific fields THEN the system SHALL only include those changed fields in the update request
4. WHEN the backend receives an update request THEN it SHALL successfully validate and process requests containing only the modified fields

### Requirement 2

**User Story:** As a user, I want the fuel entry edit form to behave consistently with standard form editing patterns, so that I have a familiar and predictable user experience.

#### Acceptance Criteria

1. WHEN a user opens the edit form for a fuel entry THEN the form SHALL be pre-populated with the current values
2. WHEN a user modifies form fields and submits THEN the system SHALL detect which fields were changed from their original values
3. WHEN a user submits the form without making any changes THEN the system SHALL handle this gracefully without sending unnecessary update requests
4. WHEN the update is successful THEN the user SHALL see the updated entry reflected in the fuel entries list

### Requirement 3

**User Story:** As a developer, I want the frontend-backend API contract to be consistent and properly typed, so that the system is maintainable and less prone to validation errors.

#### Acceptance Criteria

1. WHEN the frontend sends an update request THEN the payload SHALL conform to the backend's `FuelEntryUpdate` model expectations
2. WHEN optional fields are not being updated THEN they SHALL be omitted from the request payload rather than sent as their current values
3. WHEN the backend validates an update request THEN it SHALL properly handle partial updates with only the fields being modified
4. WHEN validation errors occur THEN they SHALL be properly communicated to the frontend with clear error messages

### Requirement 4

**User Story:** As a system administrator, I want the application to use PostgreSQL instead of SQLite for production readiness, so that the system can handle concurrent users and provide better performance and reliability.

#### Acceptance Criteria

1. WHEN the application starts THEN it SHALL connect to a PostgreSQL database instead of SQLite
2. WHEN database migrations are run THEN all existing SQLite data SHALL be preserved and migrated to PostgreSQL
3. WHEN the application performs database operations THEN it SHALL work seamlessly with PostgreSQL without functionality loss
4. WHEN multiple users access the system concurrently THEN the PostgreSQL database SHALL handle the load without conflicts

### Requirement 5

**User Story:** As a business owner, I want the application to include Terms of Service and Privacy Policy pages, so that the application meets basic legal compliance requirements.

#### Acceptance Criteria

1. WHEN users access the application THEN they SHALL be able to view Terms of Service and Privacy Policy pages
2. WHEN users are on any page THEN they SHALL see links to Terms of Service and Privacy Policy in the footer
3. WHEN users click on Terms of Service or Privacy Policy links THEN they SHALL be taken to dedicated pages with appropriate content
4. WHEN the pages are displayed THEN they SHALL contain basic template content that can be customized for the business

### Requirement 6

**User Story:** As a user, I want improved dashboard period selection with sensible defaults and quick toggles, so that I can easily view my fuel data for different time periods.

#### Acceptance Criteria

1. WHEN a user first visits the dashboard THEN it SHALL default to showing the last 30 days of data
2. WHEN a user wants to change the time period THEN they SHALL see quick toggle options for 30 days, 90 days, Year-to-Date, and Custom
3. WHEN a user selects a quick toggle option THEN the dashboard SHALL immediately update to show data for that period
4. WHEN a user selects Custom THEN they SHALL be able to specify exact start and end dates for the period