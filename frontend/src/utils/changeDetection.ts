/**
 * Utility functions for detecting changes in form data
 */
import { FuelEntry, FuelEntryUpdate } from '../api/fuel-entries';

/**
 * Form data interface matching the component's state
 */
export interface FuelEntryFormData {
  vehicle_id: number;
  date: string;
  odometer_reading: number;
  station_name: string;
  fuel_brand: string;
  fuel_grade: string;
  quantity_liters: string;
  total_amount: string;
  notes: string;
}

/**
 * Detects changes between original fuel entry data and current form data
 * Returns an object containing only the fields that have been modified
 * 
 * @param original - The original fuel entry data
 * @param current - The current form data
 * @returns FuelEntryUpdate object with only changed fields
 */
export function detectFormChanges(
  original: FuelEntry,
  current: FuelEntryFormData
): FuelEntryUpdate {
  const changes: FuelEntryUpdate = {};

  // Compare vehicle_id
  if (original.vehicle_id !== current.vehicle_id) {
    changes.vehicle_id = current.vehicle_id;
  }

  // Compare date
  if (original.date !== current.date) {
    changes.date = current.date;
  }

  // Compare odometer_reading
  if (original.odometer_reading !== current.odometer_reading) {
    changes.odometer_reading = current.odometer_reading;
  }

  // Compare station_name
  if (original.station_name !== current.station_name) {
    changes.station_name = current.station_name;
  }

  // Compare fuel_brand
  if (original.fuel_brand !== current.fuel_brand) {
    changes.fuel_brand = current.fuel_brand;
  }

  // Compare fuel_grade
  if (original.fuel_grade !== current.fuel_grade) {
    changes.fuel_grade = current.fuel_grade;
  }

  // Compare quantity_liters (both are strings)
  if (original.quantity_liters !== current.quantity_liters) {
    changes.quantity_liters = current.quantity_liters;
  }

  // Compare total_amount (both are strings)
  if (original.total_amount !== current.total_amount) {
    changes.total_amount = current.total_amount;
  }

  // Compare notes - handle undefined/empty string cases
  const originalNotes = original.notes || '';
  const currentNotes = current.notes || '';
  if (originalNotes !== currentNotes) {
    // Only include notes if it's not empty, otherwise omit it
    if (currentNotes.trim()) {
      changes.notes = currentNotes;
    } else {
      // If notes was cleared, we need to send undefined to clear it
      changes.notes = undefined;
    }
  }

  return changes;
}

/**
 * Checks if there are any changes between original and current data
 * 
 * @param original - The original fuel entry data
 * @param current - The current form data
 * @returns true if there are changes, false otherwise
 */
export function hasFormChanges(
  original: FuelEntry,
  current: FuelEntryFormData
): boolean {
  const changes = detectFormChanges(original, current);
  return Object.keys(changes).length > 0;
}