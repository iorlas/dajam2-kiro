import React, { useState, useEffect } from 'react'
import { getBrandComparison, type BrandStatistic } from '../api/statistics'
import { getVehicles, type Vehicle } from '../api/vehicles'
import VehicleSelector from '../components/VehicleSelector'
import BrandComparisonTable from '../components/BrandComparisonTable'

export default function BrandComparison() {
  const [brandStats, setBrandStats] = useState<BrandStatistic[]>([])
  const [vehicles, setVehicles] = useState<Vehicle[]>([])
  const [selectedVehicle, setSelectedVehicle] = useState<number | undefined>(undefined)
  const [unitSystem, setUnitSystem] = useState<'metric' | 'imperial'>('metric')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  // Load vehicles on component mount
  useEffect(() => {
    const loadVehicles = async () => {
      try {
        const vehicleData = await getVehicles()
        setVehicles(vehicleData)
      } catch (err) {
        console.error('Failed to load vehicles:', err)
      }
    }
    loadVehicles()
  }, [])

  // Load brand comparison data when parameters change
  useEffect(() => {
    const loadBrandData = async () => {
      setLoading(true)
      setError(null)
      
      try {
        const params = {
          vehicle_id: selectedVehicle,
          unit_system: unitSystem,
          currency: 'USD'
        }

        const data = await getBrandComparison(params)
        setBrandStats(data)
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load brand comparison data')
      } finally {
        setLoading(false)
      }
    }

    loadBrandData()
  }, [selectedVehicle, unitSystem])

  if (loading) {
    return (
      <div className="p-6">
        <div className="animate-pulse">
          <div className="h-8 bg-gray-200 rounded w-1/3 mb-6"></div>
          <div className="h-64 bg-gray-200 rounded-lg"></div>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="p-6">
        <div className="bg-red-50 border border-red-200 rounded-md p-4">
          <h3 className="text-lg font-medium text-red-800">Error Loading Brand Comparison</h3>
          <p className="text-red-600 mt-2">{error}</p>
        </div>
      </div>
    )
  }

  return (
    <div className="p-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-900 mb-4 sm:mb-0">Brand Comparison</h1>
        
        <div className="flex flex-col sm:flex-row gap-4">
          <VehicleSelector
            vehicles={vehicles}
            selectedVehicle={selectedVehicle}
            onVehicleChange={setSelectedVehicle}
          />
          
          <select
            value={unitSystem}
            onChange={(e) => setUnitSystem(e.target.value as 'metric' | 'imperial')}
            className="px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="metric">Metric</option>
            <option value="imperial">Imperial</option>
          </select>
        </div>
      </div>

      <div className="bg-white rounded-lg shadow">
        <div className="p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">
            Fuel Brand & Grade Statistics
          </h2>
          <p className="text-gray-600 mb-6">
            Compare fuel efficiency, costs, and usage across different brands and grades.
            {selectedVehicle ? ` Showing data for selected vehicle.` : ` Showing data for all vehicles.`}
          </p>
          
          {brandStats.length > 0 ? (
            <BrandComparisonTable 
              data={brandStats} 
              unitSystem={unitSystem}
            />
          ) : (
            <div className="text-center py-12">
              <div className="text-gray-400 text-6xl mb-4">⛽</div>
              <h3 className="text-lg font-medium text-gray-900 mb-2">No Data Available</h3>
              <p className="text-gray-600">
                No fuel entries found for the selected criteria. Add some fuel entries to see brand comparisons.
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}