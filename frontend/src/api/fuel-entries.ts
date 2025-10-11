/**
 * API client functions for fuel entries
 */
import { API_BASE_URL } from './config';

export interface FuelEntry {
  id: number;
  vehicle_id: number;
  vehicle_name: string;
  date: string;
  odometer_reading: number;
  station_name: string;
  fuel_brand: string;
  fuel_grade: string;
  quantity_liters: string;
  total_amount: string;
  notes?: string;
  unit_price: string;
  distance_since_last?: number;
  consumption_l100km?: string;
  cost_per_km?: string;
  created_at: string;
  updated_at: string;
}

export interface FuelEntryCreate {
  vehicle_id: number;
  date: string;
  odometer_reading: number;
  station_name: string;
  fuel_brand: string;
  fuel_grade: string;
  quantity_liters: string;
  total_amount: string;
  notes?: string;
}

export interface FuelEntryUpdate {
  vehicle_id?: number;
  date?: string;
  odometer_reading?: number;
  station_name?: string;
  fuel_brand?: string;
  fuel_grade?: string;
  quantity_liters?: string;
  total_amount?: string;
  notes?: string;
}

export interface FuelEntryListResponse {
  entries: FuelEntry[];
  total_count: number;
  page: number;
  page_size: number;
  total_pages: number;
}

export interface FuelEntryFilters {
  page?: number;
  page_size?: number;
  vehicle_id?: number;
  date_from?: string;
  date_to?: string;
  station_name?: string;
  fuel_brand?: string;
  fuel_grade?: string;
  sort_by?: 'date' | 'odometer_reading' | 'station_name' | 'fuel_brand' | 'fuel_grade';
  sort_order?: 'asc' | 'desc';
}

const API_BASE = `${API_BASE_URL}/fuel-entries/`;

/**
 * Create a new fuel entry
 */
export async function createFuelEntry(data: FuelEntryCreate): Promise<FuelEntry> {
  const response = await fetch(API_BASE, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    credentials: 'include',
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const error = await response.json();
    if (error.detail?.errors) {
      // Create a custom error with structured validation data
      const validationError = new Error('Validation failed');
      (validationError as any).validationErrors = error.detail.errors;
      throw validationError;
    }
    throw new Error(error.detail || 'Failed to create fuel entry');
  }

  return response.json();
}

/**
 * Get fuel entries with optional filtering
 */
export async function getFuelEntries(filters: FuelEntryFilters = {}): Promise<FuelEntryListResponse> {
  const params = new URLSearchParams();
  
  Object.entries(filters).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      params.append(key, value.toString());
    }
  });

  const response = await fetch(`${API_BASE}?${params}`, {
    credentials: 'include',
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to fetch fuel entries');
  }

  return response.json();
}

/**
 * Get a specific fuel entry by ID
 */
export async function getFuelEntry(id: number): Promise<FuelEntry> {
  const response = await fetch(`${API_BASE}/${id}`, {
    credentials: 'include',
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to fetch fuel entry');
  }

  return response.json();
}

/**
 * Update a fuel entry
 */
export async function updateFuelEntry(id: number, data: FuelEntryUpdate): Promise<FuelEntry> {
  const response = await fetch(`${API_BASE}/${id}/`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
    },
    credentials: 'include',
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const error = await response.json();
    if (error.detail?.errors) {
      // Create a custom error with structured validation data
      const validationError = new Error('Validation failed');
      (validationError as any).validationErrors = error.detail.errors;
      throw validationError;
    }
    throw new Error(error.detail || 'Failed to update fuel entry');
  }

  return response.json();
}

/**
 * Delete a fuel entry
 */
export async function deleteFuelEntry(id: number): Promise<void> {
  const response = await fetch(`${API_BASE}/${id}/`, {
    method: 'DELETE',
    credentials: 'include',
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to delete fuel entry');
  }
}