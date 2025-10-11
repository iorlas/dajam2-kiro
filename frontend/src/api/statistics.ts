/**
 * Statistics API client functions
 */
import { apiClient } from './client'

export interface DashboardStats {
  period_days: number
  vehicle_id?: number
  vehicle_name?: string
  fill_up_count: number
  average_cost_per_unit?: string
  average_consumption?: string
  average_distance_per_day?: string
  average_cost_per_distance?: string
  total_spend?: string
  total_distance?: string
}

export interface BrandStatistic {
  fuel_brand: string
  fuel_grade: string
  fill_up_count: number
  average_cost_per_unit?: string
  average_consumption?: string
  average_cost_per_distance?: string
  total_spend?: string
  total_quantity?: string
}

export interface ChartDataPoint {
  date: string
  value?: number
}

export interface ChartData {
  cost_over_time: ChartDataPoint[]
  consumption_over_time: ChartDataPoint[]
}

export interface StatisticsParams {
  vehicle_id?: number
  period_days?: number
  unit_system?: 'metric' | 'imperial'
  currency?: string
}

/**
 * Get dashboard statistics
 */
export async function getDashboardStatistics(params: StatisticsParams = {}): Promise<DashboardStats> {
  const searchParams = new URLSearchParams()
  
  if (params.vehicle_id) {
    searchParams.append('vehicle_id', params.vehicle_id.toString())
  }
  if (params.period_days) {
    searchParams.append('period_days', params.period_days.toString())
  }
  if (params.unit_system) {
    searchParams.append('unit_system', params.unit_system)
  }
  if (params.currency) {
    searchParams.append('currency', params.currency)
  }

  const queryString = searchParams.toString()
  const endpoint = queryString ? `/statistics/dashboard?${queryString}` : '/statistics/dashboard'
  
  return apiClient.get<DashboardStats>(endpoint)
}

/**
 * Get brand comparison statistics
 */
export async function getBrandComparison(params: StatisticsParams = {}): Promise<BrandStatistic[]> {
  const searchParams = new URLSearchParams()
  
  if (params.vehicle_id) {
    searchParams.append('vehicle_id', params.vehicle_id.toString())
  }
  if (params.unit_system) {
    searchParams.append('unit_system', params.unit_system)
  }
  if (params.currency) {
    searchParams.append('currency', params.currency)
  }

  const queryString = searchParams.toString()
  const endpoint = queryString ? `/statistics/brand-comparison?${queryString}` : '/statistics/brand-comparison'
  
  return apiClient.get<BrandStatistic[]>(endpoint)
}

/**
 * Get chart data for cost and consumption over time
 */
export async function getChartData(params: StatisticsParams = {}): Promise<ChartData> {
  const searchParams = new URLSearchParams()
  
  if (params.vehicle_id) {
    searchParams.append('vehicle_id', params.vehicle_id.toString())
  }
  if (params.period_days) {
    searchParams.append('period_days', params.period_days.toString())
  }
  if (params.unit_system) {
    searchParams.append('unit_system', params.unit_system)
  }

  const queryString = searchParams.toString()
  const endpoint = queryString ? `/statistics/chart-data?${queryString}` : '/statistics/chart-data'
  
  return apiClient.get<ChartData>(endpoint)
}