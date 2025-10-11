/**
 * Fuel entry-related TypeScript interfaces and types.
 */

export interface FuelEntry {
  id: number;
  userId: number;
  vehicleId: number;
  date: string; // ISO date string
  odometerReading: number;
  stationName: string;
  fuelBrand: string;
  fuelGrade: string;
  quantityLiters: number;
  totalAmount: number;
  notes?: string;
  createdAt: string;
  updatedAt: string;
}

export interface CreateFuelEntryRequest {
  vehicleId: number;
  date: string;
  odometerReading: number;
  stationName: string;
  fuelBrand: string;
  fuelGrade: string;
  quantityLiters: number;
  totalAmount: number;
  notes?: string;
}

export interface UpdateFuelEntryRequest {
  vehicleId?: number;
  date?: string;
  odometerReading?: number;
  stationName?: string;
  fuelBrand?: string;
  fuelGrade?: string;
  quantityLiters?: number;
  totalAmount?: number;
  notes?: string;
}

export interface FuelEntryFilters {
  vehicleId?: number;
  startDate?: string;
  endDate?: string;
  fuelBrand?: string;
  fuelGrade?: string;
  stationName?: string;
}

export interface FuelEntryListResponse {
  entries: FuelEntryWithCalculations[];
  total: number;
  page: number;
  pageSize: number;
  totalPages: number;
}

export interface FuelEntryWithCalculations extends FuelEntry {
  calculations: import('./calculations').CalculatedMetrics;
}