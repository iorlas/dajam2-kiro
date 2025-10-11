import React, { useState, useEffect } from 'react'
import { getDashboardStatistics, getChartData, type DashboardStats, type ChartData } from '../api/statistics'
import { getVehicles, type Vehicle } from '../api/vehicles'
import StatisticsCard from '../components/StatisticsCard'
import LineChart from '../components/LineChart'
import PeriodSelector from '../components/PeriodSelector'
import VehicleSelector from '../components/VehicleSelector'

export default function Dashboard() {
  const [stats, setStats] = useState<DashboardStats | null>(null)
  const [chartData, setChartData] = useState<ChartData | null>(null)
  const [vehicles, setVehicles] = useState<Vehicle[]>([])
  const [selectedVehicle, setSelectedVehicle] = useState<number | undefined>(undefined)
  const [selectedPeriod, setSelectedPeriod] = useState<number>(30)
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

  // Load statistics and chart data when parameters change
  useEffect(() => {
    const loadData = async () => {
      setLoading(true)
      setError(null)
      
      try {
        const params = {
          vehicle_id: selectedVehicle,
          period_days: selectedPeriod,
          unit_system: unitSystem,
          currency: 'USD'
        }

        const [statsData, chartDataResult] = await Promise.all([
          getDashboardStatistics(params),
          getChartData(params)
        ])

        setStats(statsData)
        setChartData(chartDataResult)
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load dashboard data')
      } finally {
        setLoading(false)
      }
    }

    loadData()
  }, [selectedVehicle, selectedPeriod, unitSystem])

  if (loading) {
    return (
      <div className="p-4 sm:p-6">
        <div className="animate-pulse" role="status" aria-label="Loading dashboard data">
          <div className="h-8 bg-gray-200 rounded w-1/2 sm:w-1/4 mb-6"></div>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6 mb-8">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="h-32 bg-gray-200 rounded-lg"></div>
            ))}
          </div>
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 sm:gap-6">
            <div className="h-64 bg-gray-200 rounded-lg"></div>
            <div className="h-64 bg-gray-200 rounded-lg"></div>
          </div>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="p-4 sm:p-6">
        <div className="bg-red-50 border border-red-200 rounded-md p-4" role="alert">
          <h3 className="text-lg font-medium text-red-800">Error Loading Dashboard</h3>
          <p className="text-red-600 mt-2">{error}</p>
        </div>
      </div>
    )
  }

  return (
    <div className="p-4 sm:p-6">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-6 gap-4">
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        
        <div className="flex flex-col sm:flex-row gap-3 sm:gap-4">
          <VehicleSelector
            vehicles={vehicles}
            selectedVehicle={selectedVehicle}
            onVehicleChange={setSelectedVehicle}
          />
          
          <PeriodSelector
            selectedPeriod={selectedPeriod}
            onPeriodChange={setSelectedPeriod}
          />
          
          <div className="min-w-0">
            <label htmlFor="unit-system-selector" className="sr-only">
              Select unit system
            </label>
            <select
              id="unit-system-selector"
              value={unitSystem}
              onChange={(e) => setUnitSystem(e.target.value as 'metric' | 'imperial')}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 transition-colors"
              aria-label="Select unit system for measurements"
            >
              <option value="metric">Metric</option>
              <option value="imperial">Imperial</option>
            </select>
          </div>
        </div>
      </div>

      {/* Statistics Cards */}
      <section aria-labelledby="statistics-heading" className="mb-8">
        <h2 id="statistics-heading" className="sr-only">Fuel consumption statistics</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 sm:gap-6">
        <StatisticsCard
          title="Fill-ups"
          value={stats?.fill_up_count?.toString() || '0'}
          subtitle={`Last ${selectedPeriod} days`}
          icon="🚗"
        />
        
        <StatisticsCard
          title="Average Cost per Unit"
          value={stats?.average_cost_per_unit || 'N/A'}
          subtitle={unitSystem === 'metric' ? 'Per liter' : 'Per gallon'}
          icon="💰"
        />
        
        <StatisticsCard
          title="Average Consumption"
          value={stats?.average_consumption || 'N/A'}
          subtitle={unitSystem === 'metric' ? 'L/100km' : 'MPG'}
          icon="⛽"
        />
        
        <StatisticsCard
          title="Total Spend"
          value={stats?.total_spend || '$0.00'}
          subtitle={`Last ${selectedPeriod} days`}
          icon="💳"
        />
        
        <StatisticsCard
          title="Total Distance"
          value={stats?.total_distance || '0 km'}
          subtitle={`Last ${selectedPeriod} days`}
          icon="📏"
        />
        
        <StatisticsCard
          title="Average Distance/Day"
          value={stats?.average_distance_per_day || 'N/A'}
          subtitle="Daily average"
          icon="📅"
        />
        
        <StatisticsCard
          title="Cost per Distance"
          value={stats?.average_cost_per_distance || 'N/A'}
          subtitle={unitSystem === 'metric' ? 'Per km' : 'Per mile'}
          icon="💸"
        />
        
        <StatisticsCard
          title="Vehicle"
          value={stats?.vehicle_name || 'All Vehicles'}
          subtitle="Current selection"
          icon="🚙"
        />
        </div>
      </section>

      {/* Charts */}
      <section aria-labelledby="charts-heading">
        <h2 id="charts-heading" className="sr-only">Fuel consumption charts</h2>
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-4 sm:gap-6">
          <div className="bg-white p-4 sm:p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">
              Cost per Unit Over Time
            </h3>
            {chartData?.cost_over_time && chartData.cost_over_time.length > 0 ? (
              <div role="img" aria-label={`Line chart showing cost per ${unitSystem === 'metric' ? 'liter' : 'gallon'} over time`}>
                <LineChart
                  data={chartData.cost_over_time}
                  xKey="date"
                  yKey="value"
                  color="#3B82F6"
                  yAxisLabel={unitSystem === 'metric' ? 'Cost per Liter' : 'Cost per Gallon'}
                />
              </div>
            ) : (
              <div className="h-64 flex items-center justify-center text-gray-500" role="status">
                No data available for the selected period
              </div>
            )}
          </div>
          
          <div className="bg-white p-4 sm:p-6 rounded-lg shadow">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">
              Fuel Consumption Over Time
            </h3>
            {chartData?.consumption_over_time && chartData.consumption_over_time.length > 0 ? (
              <div role="img" aria-label={`Line chart showing fuel consumption in ${unitSystem === 'metric' ? 'liters per 100 kilometers' : 'miles per gallon'} over time`}>
                <LineChart
                  data={chartData.consumption_over_time}
                  xKey="date"
                  yKey="value"
                  color="#10B981"
                  yAxisLabel={unitSystem === 'metric' ? 'L/100km' : 'MPG'}
                />
              </div>
            ) : (
              <div className="h-64 flex items-center justify-center text-gray-500" role="status">
                No data available for the selected period
              </div>
            )}
          </div>
        </div>
      </section>
    </div>
  )
}