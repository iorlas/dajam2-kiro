/**
 * Unit conversion utilities for metric/imperial conversions and formatting.
 */

// Conversion constants as specified in requirements
const LITERS_PER_GALLON = 3.78541;
const KM_PER_MILE = 1.60934;

export interface UserPreferences {
  preferredCurrency: string;
  preferredDistanceUnit: 'km' | 'mi';
  preferredVolumeUnit: 'L' | 'gal';
}

export class UnitConverter {
  /**
   * Convert liters to US gallons.
   * Requirements: 2.4
   */
  static litersToGallons(liters: number | null): number | null {
    if (liters == null) return null;
    return liters / LITERS_PER_GALLON;
  }

  /**
   * Convert US gallons to liters.
   * Requirements: 2.4
   */
  static gallonsToLiters(gallons: number | null): number | null {
    if (gallons == null) return null;
    return gallons * LITERS_PER_GALLON;
  }

  /**
   * Convert kilometers to miles.
   * Requirements: 2.4
   */
  static kmToMiles(km: number | null): number | null {
    if (km == null) return null;
    return km / KM_PER_MILE;
  }

  /**
   * Convert miles to kilometers.
   * Requirements: 2.4
   */
  static milesToKm(miles: number | null): number | null {
    if (miles == null) return null;
    return miles * KM_PER_MILE;
  }

  /**
   * Convert L/100km to MPG (US gallons).
   * Requirements: 5.4
   */
  static lPer100kmToMpg(lPer100km: number | null): number | null {
    if (lPer100km == null || lPer100km <= 0) return null;
    
    // Conversion factor: 235.214583
    return 235.214583 / lPer100km;
  }

  /**
   * Convert MPG (US gallons) to L/100km.
   * Requirements: 5.4
   */
  static mpgToLPer100km(mpg: number | null): number | null {
    if (mpg == null || mpg <= 0) return null;
    
    return 235.214583 / mpg;
  }

  /**
   * Convert distance between units.
   */
  static convertDistance(value: number | null, fromUnit: string, toUnit: string): number | null {
    if (value == null) return null;
    
    if (fromUnit === toUnit) return value;
    
    if (fromUnit === 'km' && toUnit === 'mi') {
      return UnitConverter.kmToMiles(value);
    } else if (fromUnit === 'mi' && toUnit === 'km') {
      return UnitConverter.milesToKm(value);
    } else {
      throw new Error(`Unsupported distance conversion: ${fromUnit} to ${toUnit}`);
    }
  }

  /**
   * Convert volume between units.
   */
  static convertVolume(value: number | null, fromUnit: string, toUnit: string): number | null {
    if (value == null) return null;
    
    if (fromUnit === toUnit) return value;
    
    if (fromUnit === 'L' && toUnit === 'gal') {
      return UnitConverter.litersToGallons(value);
    } else if (fromUnit === 'gal' && toUnit === 'L') {
      return UnitConverter.gallonsToLiters(value);
    } else {
      throw new Error(`Unsupported volume conversion: ${fromUnit} to ${toUnit}`);
    }
  }
}

export class NumberFormatter {
  /**
   * Format currency amount with locale-aware formatting.
   * Requirements: 2.3
   */
  static formatCurrency(
    amount: number | null, 
    currencyCode: string = 'USD', 
    decimalPlaces: number = 2
  ): string | null {
    if (amount == null) return null;
    
    // Currency symbols mapping
    const currencySymbols: Record<string, string> = {
      'USD': '$',
      'EUR': '€',
      'GBP': '£',
      'CAD': 'C$',
      'AUD': 'A$',
      'JPY': '¥'
    };
    
    const symbol = currencySymbols[currencyCode] || currencyCode;
    
    return `${symbol}${amount.toFixed(decimalPlaces)}`;
  }

  /**
   * Format distance with appropriate decimal places.
   * Requirements: 5.8
   */
  static formatDistance(distance: number | null, unit: string, decimalPlaces: number = 0): string | null {
    if (distance == null) return null;
    
    if (decimalPlaces === 0) {
      return `${Math.round(distance)} ${unit}`;
    } else {
      return `${distance.toFixed(decimalPlaces)} ${unit}`;
    }
  }

  /**
   * Format volume with appropriate decimal places.
   * Requirements: 5.6, 5.7
   */
  static formatVolume(volume: number | null, unit: string, decimalPlaces: number = 1): string | null {
    if (volume == null) return null;
    
    return `${volume.toFixed(decimalPlaces)} ${unit}`;
  }

  /**
   * Format fuel consumption with appropriate units and decimal places.
   * Requirements: 5.6, 5.7
   */
  static formatConsumption(consumption: number | null, unitSystem: 'metric' | 'imperial'): string | null {
    if (consumption == null) return null;
    
    if (unitSystem === 'metric') {
      return `${consumption.toFixed(1)} L/100km`;
    } else {
      return `${consumption.toFixed(1)} MPG`;
    }
  }

  /**
   * Format unit price (price per liter/gallon).
   * Requirements: 5.7
   */
  static formatUnitPrice(price: number | null, volumeUnit: string, currencyCode: string = 'USD'): string | null {
    if (price == null) return null;
    
    const formattedPrice = NumberFormatter.formatCurrency(price, currencyCode, 3);
    if (!formattedPrice) return null;
    return `${formattedPrice}/${volumeUnit}`;
  }

  /**
   * Format cost per distance (cost per km/mile).
   * Requirements: 5.5
   */
  static formatCostPerDistance(cost: number | null, distanceUnit: string, currencyCode: string = 'USD'): string | null {
    if (cost == null) return null;
    
    const formattedCost = NumberFormatter.formatCurrency(cost, currencyCode, 3);
    if (!formattedCost) return null;
    return `${formattedCost}/${distanceUnit}`;
  }
}

export interface DisplayValue {
  value: number | null;
  display: string | null;
}

/**
 * Convert and format values according to user preferences.
 * Requirements: 2.2, 2.3, 2.4
 */
export function getUserDisplayValues(
  value: number | null,
  valueType: 'distance' | 'volume' | 'consumption' | 'unit_price' | 'cost_per_distance',
  userPreferences: UserPreferences,
  sourceUnits?: { distance?: string; volume?: string }
): DisplayValue {
  if (value == null) {
    return { value: null, display: null };
  }

  // Default source units (canonical format)
  const defaultSource = { distance: 'km', volume: 'L' };
  const source = { ...defaultSource, ...sourceUnits };

  const { preferredDistanceUnit, preferredVolumeUnit, preferredCurrency } = userPreferences;

  let convertedValue: number | null;
  let display: string | null;

  switch (valueType) {
    case 'distance':
      convertedValue = UnitConverter.convertDistance(value, source.distance!, preferredDistanceUnit);
      display = NumberFormatter.formatDistance(convertedValue, preferredDistanceUnit);
      break;

    case 'volume':
      convertedValue = UnitConverter.convertVolume(value, source.volume!, preferredVolumeUnit);
      display = NumberFormatter.formatVolume(convertedValue, preferredVolumeUnit);
      break;

    case 'consumption':
      // Convert L/100km to user's preferred consumption format
      if (preferredDistanceUnit === 'mi' && preferredVolumeUnit === 'gal') {
        // Convert to MPG
        convertedValue = UnitConverter.lPer100kmToMpg(value);
        display = NumberFormatter.formatConsumption(convertedValue, 'imperial');
      } else {
        // Keep as L/100km (even if user prefers miles, we show L/100km for consistency)
        convertedValue = value;
        display = NumberFormatter.formatConsumption(convertedValue, 'metric');
      }
      break;

    case 'unit_price':
      // Convert price per liter to price per user's volume unit
      if (preferredVolumeUnit === 'gal') {
        // Convert from price/L to price/gal
        convertedValue = value * LITERS_PER_GALLON;
      } else {
        convertedValue = value;
      }
      display = NumberFormatter.formatUnitPrice(convertedValue, preferredVolumeUnit, preferredCurrency);
      break;

    case 'cost_per_distance':
      // Convert cost per km to cost per user's distance unit
      if (preferredDistanceUnit === 'mi') {
        // Convert from cost/km to cost/mile
        convertedValue = value * KM_PER_MILE;
      } else {
        convertedValue = value;
      }
      display = NumberFormatter.formatCostPerDistance(convertedValue, preferredDistanceUnit, preferredCurrency);
      break;

    default:
      throw new Error(`Unsupported value type: ${valueType}`);
  }

  return {
    value: convertedValue,
    display
  };
}

/**
 * Get unit labels for display based on user preferences.
 */
export function getUnitLabels(userPreferences: UserPreferences) {
  const { preferredDistanceUnit, preferredVolumeUnit } = userPreferences;
  
  return {
    distance: preferredDistanceUnit,
    volume: preferredVolumeUnit,
    consumption: preferredDistanceUnit === 'mi' && preferredVolumeUnit === 'gal' ? 'MPG' : 'L/100km',
    unitPrice: `per ${preferredVolumeUnit}`,
    costPerDistance: `per ${preferredDistanceUnit}`
  };
}