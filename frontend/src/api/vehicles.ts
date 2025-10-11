/**
 * Vehicle management API client functions.
 */
import { Vehicle, CreateVehicleRequest, UpdateVehicleRequest } from '../types/vehicle';

export type { Vehicle };
import { apiClient } from './client';

/**
 * Get all vehicles for the current user.
 */
export async function getVehicles(): Promise<Vehicle[]> {
  return apiClient.get<Vehicle[]>('/vehicles');
}

/**
 * Get a specific vehicle by ID.
 */
export async function getVehicle(vehicleId: number): Promise<Vehicle> {
  return apiClient.get<Vehicle>(`/vehicles/${vehicleId}`);
}

/**
 * Create a new vehicle.
 */
export async function createVehicle(vehicleData: CreateVehicleRequest): Promise<Vehicle> {
  return apiClient.post<Vehicle>('/vehicles', vehicleData);
}

/**
 * Update an existing vehicle.
 */
export async function updateVehicle(vehicleId: number, vehicleData: UpdateVehicleRequest): Promise<Vehicle> {
  return apiClient.put<Vehicle>(`/vehicles/${vehicleId}`, vehicleData);
}

/**
 * Delete a vehicle.
 */
export async function deleteVehicle(vehicleId: number): Promise<{ message: string; deletedFuelEntries: number }> {
  return apiClient.delete<{ message: string; deletedFuelEntries: number }>(`/vehicles/${vehicleId}`);
}