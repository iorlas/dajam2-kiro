/**
 * Calculation-related TypeScript interfaces and types.
 */

export interface CalculatedMetrics {
  distanceSinceLast?: number;
  unitPrice: number;
  consumptionL100km?: number;
  consumptionMPG?: number;
  costPerKm?: number;
  costPerMile?: number;
}

export interface RollingAverages {
  costPerLiter: number;
  consumption: number;
  distancePerDay: number;
  costPerKm: number;
  totalSpend: number;
  totalDistance: number;
  fillUpCount: number;
  averageFillUpAmount: number;
}

export interface BrandStatistics {
  brand: string;
  grade: string;
  fillUpCount: number;
  averageCostPerLiter: number;
  averageConsumption: number;
  averageCostPerKm: number;
  totalSpend: number;
  totalQuantity: number;
}

export interface ChartDataPoint {
  date: string;
  value: number;
  label?: string;
}

export interface ConsumptionTrend {
  date: string;
  consumptionL100km: number;
  consumptionMPG: number;
  distance: number;
}

export interface CostTrend {
  date: string;
  costPerLiter: number;
  costPerKm: number;
  totalAmount: number;
}