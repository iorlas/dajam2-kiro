import React from 'react'
import { Vehicle } from '../api/vehicles'

interface VehicleSelectorProps {
  vehicles: Vehicle[]
  selectedVehicle?: number
  onVehicleChange: (vehicleId?: number) => void
}

export default function VehicleSelector({ 
  vehicles, 
  selectedVehicle, 
  onVehicleChange 
}: VehicleSelectorProps) {
  return (
    <select
      value={selectedVehicle || ''}
      onChange={(e) => onVehicleChange(e.target.value ? Number(e.target.value) : undefined)}
      className="px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
    >
      <option value="">All Vehicles</option>
      {vehicles.map((vehicle) => (
        <option key={vehicle.id} value={vehicle.id}>
          {vehicle.name}
        </option>
      ))}
    </select>
  )
}