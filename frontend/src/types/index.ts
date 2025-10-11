/**
 * Main types export file for the Fuel Tracker application.
 */

// User types
export * from './user';

// Vehicle types
export * from './vehicle';

// Fuel entry types
export * from './fuel-entry';

// Calculation types
export * from './calculations';

// Statistics types
export * from './statistics';

// API types
export * from './api';

// UI types
export * from './ui';

// Common utility types
export type Nullable<T> = T | null;
export type Optional<T> = T | undefined;
export type ID = number;
export type Timestamp = string;

// Unit system types
export type DistanceUnit = 'km' | 'mi';
export type VolumeUnit = 'L' | 'gal';
export type CurrencyCode = string; // ISO 4217 currency codes

// Date range type
export interface DateRange {
  start: string;
  end: string;
}

// Generic entity interface
export interface BaseEntity {
  id: ID;
  createdAt: Timestamp;
  updatedAt: Timestamp;
}