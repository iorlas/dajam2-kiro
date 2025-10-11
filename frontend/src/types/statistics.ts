/**
 * Statistics and dashboard-related TypeScript interfaces and types.
 */

import { RollingAverages, BrandStatistics, ChartDataPoint, ConsumptionTrend, CostTrend } from './calculations';

export interface DashboardStats {
  rollingAverages: RollingAverages;
  chartData: {
    costOverTime: CostTrend[];
    consumptionOverTime: ConsumptionTrend[];
  };
  period: StatisticsPeriod;
  vehicleId?: number;
}

export interface StatisticsFilters {
  vehicleId?: number;
  period: StatisticsPeriod;
  startDate?: string;
  endDate?: string;
}

export type StatisticsPeriod = 'last30days' | 'last90days' | 'yearToDate' | 'allTime' | 'custom';

export interface BrandComparisonResponse {
  brandStats: BrandStatistics[];
  period: StatisticsPeriod;
  vehicleId?: number;
}

export interface RollingAveragesResponse {
  averages: RollingAverages;
  period: StatisticsPeriod;
  days: number;
  vehicleId?: number;
}

export interface StatisticsSummary {
  totalVehicles: number;
  totalFillUps: number;
  totalDistance: number;
  totalSpend: number;
  averageEfficiency: number;
  averageCostPerLiter: number;
  dateRange: {
    start: string;
    end: string;
  };
}