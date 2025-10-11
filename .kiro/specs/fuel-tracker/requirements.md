# Requirements Document

## Introduction

The Fuel Tracker is a local-first web application that helps individual drivers record fuel fill-ups and analyze consumption and costs over time. The application supports multi-vehicle tracking, provides comprehensive statistics and dashboards, and maintains all data locally without external service dependencies. Users can log fuel purchases with detailed information including station, brand, grade, quantity, and cost, then view calculated metrics like fuel efficiency, cost per kilometer, and rolling averages across different time periods.

## Requirements

### Requirement 1: User Authentication and Account Management

**User Story:** As a driver, I want to create and manage my account securely, so that my fuel data is protected and accessible only to me.

#### Acceptance Criteria

1. WHEN a user provides an unused email and valid password THEN the system SHALL create an account and sign them in automatically
2. WHEN a user provides an email THEN the system SHALL validate the email format and uniqueness
3. WHEN a user creates a password THEN the system SHALL enforce minimum 8 characters with at least 1 letter and 1 number
4. WHEN a user signs in with valid credentials THEN the system SHALL create a session that persists until logout or expiration
5. WHEN a user logs out THEN the system SHALL invalidate their session immediately
6. WHEN passwords are stored THEN the system SHALL use strong one-way hashing
7. WHEN sessions are managed THEN the system SHALL use HTTP-only, Secure cookies

### Requirement 2: User Profile and Settings Management

**User Story:** As a driver, I want to customize my display preferences and units, so that the application shows data in my preferred format.

#### Acceptance Criteria

1. WHEN a user accesses profile settings THEN the system SHALL display fields for display name, preferred currency, distance unit, volume unit, and time zone
2. WHEN a user changes unit preferences THEN the system SHALL update all calculated statistics and labels without altering stored data
3. WHEN displaying currency THEN the system SHALL show 2 decimal places using locale-aware formatting
4. WHEN converting between metric and imperial THEN the system SHALL use 1 US gallon = 3.78541 L and 1 mile = 1.60934 km
5. WHEN storing data THEN the system SHALL maintain metric units (km, L) as canonical format

### Requirement 3: Vehicle Management

**User Story:** As a driver with multiple vehicles, I want to manage my vehicles separately, so that I can track fuel consumption for each car independently.

#### Acceptance Criteria

1. WHEN a user adds a vehicle THEN the system SHALL require a name/label and allow optional make, model, year, and fuel type
2. WHEN a user views vehicles THEN the system SHALL display a list of all their vehicles with edit and delete options
3. WHEN a user deletes a vehicle THEN the system SHALL remove the vehicle and all associated fuel entries
4. WHEN fuel entries are created THEN the system SHALL associate each entry with a specific vehicle
5. WHEN statistics are calculated THEN the system SHALL allow scoping to one vehicle or aggregating across all vehicles

### Requirement 4: Fuel Entry Management

**User Story:** As a driver, I want to record detailed information about each fuel fill-up, so that I can track my fuel consumption and costs accurately.

#### Acceptance Criteria

1. WHEN a user creates a fill-up entry THEN the system SHALL require vehicle, date, odometer reading, station name, fuel brand, fuel grade, quantity in liters, and total amount
2. WHEN a user provides odometer reading THEN the system SHALL validate it is greater than the previous entry for the same vehicle
3. WHEN a user enters quantity or amount THEN the system SHALL prevent negative or zero values
4. WHEN a user enters a date THEN the system SHALL prevent future dates beyond today
5. WHEN a user edits an entry THEN the system SHALL update history and recalculate all affected statistics
6. WHEN a user deletes an entry THEN the system SHALL recalculate distances and statistics for adjacent entries
7. WHEN entries are displayed THEN the system SHALL sort by date descending with pagination of 25 per page
8. WHEN filtering entries THEN the system SHALL support filters by date range, brand, grade, station, and vehicle

### Requirement 5: Fuel Consumption and Cost Calculations

**User Story:** As a driver, I want to see calculated metrics for each fill-up and aggregated statistics, so that I can understand my fuel efficiency and spending patterns.

#### Acceptance Criteria

1. WHEN an entry is created after the baseline THEN the system SHALL calculate distance since last fill-up as current odometer minus previous odometer
2. WHEN quantity and total are provided THEN the system SHALL calculate unit price as total divided by liters
3. WHEN distance and quantity are available THEN the system SHALL calculate consumption as (liters / distance) × 100 for L/100km
4. WHEN displaying imperial units THEN the system SHALL calculate MPG as distance in miles divided by volume in gallons
5. WHEN distance is available THEN the system SHALL calculate cost per km as total divided by distance
6. WHEN displaying efficiency THEN the system SHALL show L/100km with 1 decimal place and MPG with 1 decimal place
7. WHEN displaying prices THEN the system SHALL show 2-3 decimal places for cost per liter
8. WHEN displaying distances THEN the system SHALL show integer values for km/mi

### Requirement 6: Rolling Statistics and Aggregations

**User Story:** As a driver, I want to see rolling averages and aggregated statistics over different time periods, so that I can track trends in my fuel consumption and costs.

#### Acceptance Criteria

1. WHEN calculating rolling statistics THEN the system SHALL default to last 30 days with configurable time windows
2. WHEN displaying rolling averages THEN the system SHALL show average cost per liter, average consumption, average distance per day, average cost per km, total spend, and total distance
3. WHEN grouping by brand and grade THEN the system SHALL calculate all-time averages for consumption, cost per liter, and cost per km
4. WHEN brand statistics are displayed THEN the system SHALL show number of fill-ups per brand and grade
5. WHEN data changes THEN the system SHALL update all aggregated statistics immediately
6. WHEN no data exists for selected period THEN the system SHALL display appropriate empty-state messaging

### Requirement 7: Dashboard and Statistics Display

**User Story:** As a driver, I want to view comprehensive dashboards and statistics, so that I can analyze my fuel consumption patterns and make informed decisions.

#### Acceptance Criteria

1. WHEN accessing the dashboard THEN the system SHALL display cards for current rolling averages, total spend, total distance, and average metrics
2. WHEN viewing charts THEN the system SHALL show cost per liter over time and consumption over time as line charts
3. WHEN selecting time periods THEN the system SHALL support last 30/90 days, year-to-date, and custom date ranges
4. WHEN selecting vehicles THEN the system SHALL allow viewing per vehicle or all vehicles combined
5. WHEN period or vehicle selection changes THEN the system SHALL update all widgets and charts immediately
6. WHEN viewing brand comparison THEN the system SHALL display a table with brand × average metrics and fill-up counts

### Requirement 8: Data Security and Privacy

**User Story:** As a driver, I want my fuel data to be secure and private, so that only I can access my personal information.

#### Acceptance Criteria

1. WHEN users access data THEN the system SHALL enforce strict data isolation so users can only access their own data
2. WHEN authentication events occur THEN the system SHALL log sign-ins and password reset requests in the database
3. WHEN storing personal information THEN the system SHALL store only necessary fields like email
4. WHEN a user requests account deletion THEN the system SHALL perform hard-delete of all user data
5. WHEN providing data export THEN the system SHALL support CSV format for GDPR compliance
6. WHEN errors occur THEN the system SHALL display user-friendly messages without exposing stack traces

### Requirement 9: Performance and Reliability

**User Story:** As a driver, I want the application to be fast and reliable, so that I can efficiently manage my fuel data without delays.

#### Acceptance Criteria

1. WHEN pages load THEN the system SHALL render first meaningful content within 2 seconds on typical broadband connections
2. WHEN querying up to 5,000 entries THEN the system SHALL complete history and dashboard queries within 500ms server-side (p95)
3. WHEN errors occur THEN the system SHALL log them with correlation IDs for debugging
4. WHEN handling errors THEN the system SHALL provide graceful degradation and recovery

### Requirement 10: Cross-Platform Compatibility

**User Story:** As a driver using different devices, I want the application to work consistently across browsers and screen sizes, so that I can access my data anywhere.

#### Acceptance Criteria

1. WHEN using browsers THEN the system SHALL support the latest two major versions of Chrome
2. WHEN accessing on mobile THEN the system SHALL provide responsive design for screens ≥360px width
3. WHEN accessing on desktop THEN the system SHALL provide responsive design for screens ≥1280px width
4. WHEN using the interface THEN the system SHALL provide consistent user experience across all supported platforms