/**
 * Vehicle management API client functions.
 */
import { Vehicle, CreateVehicleRequest, UpdateVehicleRequest } from '../types/vehicle';

const API_BASE_URL = 'http://localhost:8000/api';

/**
 * Get all vehicles for the current user.
 */
export async function getVehicles(): Promise<Vehicle[]> {
  const response = await fetch(`${API_BASE_URL}/vehicles`, {
    method: 'GET',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to fetch vehicles');
  }

  return response.json();
}

/**
 * Get a specific vehicle by ID.
 */
export async function getVehicle(vehicleId: number): Promise<Vehicle> {
  const response = await fetch(`${API_BASE_URL}/vehicles/${vehicleId}`, {
    method: 'GET',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to fetch vehicle');
  }

  return response.json();
}

/**
 * Create a new vehicle.
 */
export async function createVehicle(vehicleData: CreateVehicleRequest): Promise<Vehicle> {
  const response = await fetch(`${API_BASE_URL}/vehicles`, {
    method: 'POST',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(vehicleData),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to create vehicle');
  }

  return response.json();
}

/**
 * Update an existing vehicle.
 */
export async function updateVehicle(vehicleId: number, vehicleData: UpdateVehicleRequest): Promise<Vehicle> {
  const response = await fetch(`${API_BASE_URL}/vehicles/${vehicleId}`, {
    method: 'PUT',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(vehicleData),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to update vehicle');
  }

  return response.json();
}

/**
 * Delete a vehicle.
 */
export async function deleteVehicle(vehicleId: number): Promise<{ message: string; deletedFuelEntries: number }> {
  const response = await fetch(`${API_BASE_URL}/vehicles/${vehicleId}`, {
    method: 'DELETE',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to delete vehicle');
  }

  return response.json();
}