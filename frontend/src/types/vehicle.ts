/**
 * Vehicle-related TypeScript interfaces and types.
 */

export interface Vehicle {
  id: number;
  userId: number;
  name: string;
  make?: string;
  model?: string;
  year?: number;
  fuelType?: string;
  createdAt: string;
  updatedAt: string;
}

export interface CreateVehicleRequest {
  name: string;
  make?: string;
  model?: string;
  year?: number;
  fuelType?: string;
}

export interface UpdateVehicleRequest {
  name?: string;
  make?: string;
  model?: string;
  year?: number;
  fuelType?: string;
}

export interface VehicleListResponse {
  vehicles: Vehicle[];
  total: number;
}