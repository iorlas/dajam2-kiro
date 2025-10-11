/**
 * Tests for change detection utility functions
 */
import { detectFormChanges, hasFormChanges, FuelEntryFormData } from '../changeDetection';
import { FuelEntry } from '../../api/fuel-entries';

// Mock fuel entry data
const mockOriginalEntry: FuelEntry = {
  id: 1,
  vehicle_id: 1,
  vehicle_name: 'Test Vehicle',
  date: '2024-01-15',
  odometer_reading: 50000,
  station_name: 'Shell Station',
  fuel_brand: 'Shell',
  fuel_grade: 'Regular',
  quantity_liters: '40.5',
  total_amount: '65.50',
  notes: 'Test notes',
  unit_price: '1.617',
  distance_since_last: 500,
  consumption_l100km: '8.1',
  cost_per_km: '0.131',
  created_at: '2024-01-15T10:00:00Z',
  updated_at: '2024-01-15T10:00:00Z'
};

const mockFormData: FuelEntryFormData = {
  vehicle_id: 1,
  date: '2024-01-15',
  odometer_reading: 50000,
  station_name: 'Shell Station',
  fuel_brand: 'Shell',
  fuel_grade: 'Regular',
  quantity_liters: '40.5',
  total_amount: '65.50',
  notes: 'Test notes'
};

describe('detectFormChanges', () => {
  test('should return empty object when no changes', () => {
    const changes = detectFormChanges(mockOriginalEntry, mockFormData);
    expect(Object.keys(changes)).toHaveLength(0);
  });

  test('should detect single field change', () => {
    const modifiedFormData = {
      ...mockFormData,
      station_name: 'BP Station'
    };
    
    const changes = detectFormChanges(mockOriginalEntry, modifiedFormData);
    expect(changes).toEqual({
      station_name: 'BP Station'
    });
  });

  test('should detect multiple field changes', () => {
    const modifiedFormData = {
      ...mockFormData,
      station_name: 'BP Station',
      fuel_brand: 'BP',
      quantity_liters: '45.0'
    };
    
    const changes = detectFormChanges(mockOriginalEntry, modifiedFormData);
    expect(changes).toEqual({
      station_name: 'BP Station',
      fuel_brand: 'BP',
      quantity_liters: '45.0'
    });
  });

  test('should handle notes being cleared', () => {
    const modifiedFormData = {
      ...mockFormData,
      notes: ''
    };
    
    const changes = detectFormChanges(mockOriginalEntry, modifiedFormData);
    expect(changes).toEqual({
      notes: undefined
    });
  });

  test('should handle notes being added when originally empty', () => {
    const originalWithoutNotes = {
      ...mockOriginalEntry,
      notes: undefined
    };
    
    const modifiedFormData = {
      ...mockFormData,
      notes: 'New notes'
    };
    
    const changes = detectFormChanges(originalWithoutNotes, modifiedFormData);
    expect(changes).toEqual({
      notes: 'New notes'
    });
  });

  test('should detect numeric field changes', () => {
    const modifiedFormData = {
      ...mockFormData,
      vehicle_id: 2,
      odometer_reading: 51000
    };
    
    const changes = detectFormChanges(mockOriginalEntry, modifiedFormData);
    expect(changes).toEqual({
      vehicle_id: 2,
      odometer_reading: 51000
    });
  });
});

describe('hasFormChanges', () => {
  test('should return false when no changes', () => {
    const hasChanges = hasFormChanges(mockOriginalEntry, mockFormData);
    expect(hasChanges).toBe(false);
  });

  test('should return true when changes exist', () => {
    const modifiedFormData = {
      ...mockFormData,
      station_name: 'BP Station'
    };
    
    const hasChanges = hasFormChanges(mockOriginalEntry, modifiedFormData);
    expect(hasChanges).toBe(true);
  });
});