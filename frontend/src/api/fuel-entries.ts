/**
 * API client functions for fuel entries
 */
import { apiClient } from './client';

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

/**
 * Create a new fuel entry
 */
export async function createFuelEntry(data: FuelEntryCreate): Promise<FuelEntry> {
  return apiClient.post<FuelEntry>('/fuel-entries', data);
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

  const queryString = params.toString();
  const endpoint = queryString ? `/fuel-entries?${queryString}` : '/fuel-entries';
  
  return apiClient.get<FuelEntryListResponse>(endpoint);
}

/**
 * Get a specific fuel entry by ID
 */
export async function getFuelEntry(id: number): Promise<FuelEntry> {
  return apiClient.get<FuelEntry>(`/fuel-entries/${id}`);
}

/**
 * Update a fuel entry
 */
export async function updateFuelEntry(id: number, data: FuelEntryUpdate): Promise<FuelEntry> {
  return apiClient.put<FuelEntry>(`/fuel-entries/${id}`, data);
}

/**
 * Delete a fuel entry
 */
export async function deleteFuelEntry(id: number): Promise<void> {
  return apiClient.delete<void>(`/fuel-entries/${id}`);
}