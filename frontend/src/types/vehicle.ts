/**
 * Vehicle-related TypeScript interfaces and types.
 */

export interface Vehicle {
  id: number;
  user_id: number;
  name: string;
  make?: string;
  model?: string;
  year?: number;
  fuel_type?: string;
  created_at: string;
  updated_at: string;
}

export interface CreateVehicleRequest {
  name: string;
  make?: string;
  model?: string;
  year?: number;
  fuel_type?: string;
}

export interface UpdateVehicleRequest {
  name?: string;
  make?: string;
  model?: string;
  year?: number;
  fuel_type?: string;
}

export interface VehicleListResponse {
  vehicles: Vehicle[];
  total: number;
}