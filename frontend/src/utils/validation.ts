/**
 * Client-side form validation utilities.
 */

export interface ValidationResult {
  isValid: boolean;
  errors: Record<string, string>;
}

export interface FieldValidationResult {
  isValid: boolean;
  error?: string;
}

/**
 * Validate email format.
 */
export function validateEmail(email: string): FieldValidationResult {
  if (!email) {
    return { isValid: false, error: 'Email is required' };
  }

  const emailRegex = /^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$/;
  
  if (!emailRegex.test(email)) {
    return { isValid: false, error: 'Invalid email format' };
  }

  if (email.length > 255) {
    return { isValid: false, error: 'Email address is too long' };
  }

  return { isValid: true };
}

/**
 * Validate password strength.
 */
export function validatePassword(password: string): FieldValidationResult {
  if (!password) {
    return { isValid: false, error: 'Password is required' };
  }

  if (password.length < 8) {
    return { isValid: false, error: 'Password must be at least 8 characters long' };
  }

  if (password.length > 128) {
    return { isValid: false, error: 'Password is too long' };
  }

  const hasLetter = /[a-zA-Z]/.test(password);
  const hasNumber = /\d/.test(password);

  if (!hasLetter) {
    return { isValid: false, error: 'Password must contain at least one letter' };
  }

  if (!hasNumber) {
    return { isValid: false, error: 'Password must contain at least one number' };
  }

  return { isValid: true };
}

/**
 * Validate required field.
 */
export function validateRequired(value: any, fieldName: string): FieldValidationResult {
  if (value === null || value === undefined) {
    return { isValid: false, error: `${fieldName} is required` };
  }

  if (typeof value === 'string' && !value.trim()) {
    return { isValid: false, error: `${fieldName} is required` };
  }

  return { isValid: true };
}

/**
 * Validate string length.
 */
export function validateStringLength(
  value: string,
  fieldName: string,
  minLength: number = 0,
  maxLength?: number
): FieldValidationResult {
  if (value.length < minLength) {
    return {
      isValid: false,
      error: `${fieldName} must be at least ${minLength} characters long`
    };
  }

  if (maxLength && value.length > maxLength) {
    return {
      isValid: false,
      error: `${fieldName} must be no more than ${maxLength} characters long`
    };
  }

  return { isValid: true };
}

/**
 * Validate positive number.
 */
export function validatePositiveNumber(
  value: any,
  fieldName: string,
  allowZero: boolean = false
): FieldValidationResult {
  const numValue = Number(value);

  if (isNaN(numValue)) {
    return { isValid: false, error: `${fieldName} must be a valid number` };
  }

  if (allowZero && numValue < 0) {
    return { isValid: false, error: `${fieldName} must be zero or positive` };
  }

  if (!allowZero && numValue <= 0) {
    return { isValid: false, error: `${fieldName} must be positive` };
  }

  return { isValid: true };
}

/**
 * Validate integer range.
 */
export function validateIntegerRange(
  value: any,
  fieldName: string,
  minValue?: number,
  maxValue?: number
): FieldValidationResult {
  const intValue = parseInt(value, 10);

  if (isNaN(intValue)) {
    return { isValid: false, error: `${fieldName} must be a valid integer` };
  }

  if (minValue !== undefined && intValue < minValue) {
    return {
      isValid: false,
      error: `${fieldName} must be at least ${minValue}`
    };
  }

  if (maxValue !== undefined && intValue > maxValue) {
    return {
      isValid: false,
      error: `${fieldName} must be no more than ${maxValue}`
    };
  }

  return { isValid: true };
}

/**
 * Validate date is not in the future.
 */
export function validateDateNotFuture(value: string, fieldName: string): FieldValidationResult {
  if (!value) {
    return { isValid: false, error: `${fieldName} is required` };
  }

  const date = new Date(value);
  const today = new Date();
  today.setHours(23, 59, 59, 999); // End of today

  if (isNaN(date.getTime())) {
    return { isValid: false, error: `${fieldName} must be a valid date` };
  }

  if (date > today) {
    return { isValid: false, error: `${fieldName} cannot be in the future` };
  }

  return { isValid: true };
}

/**
 * Validate vehicle data.
 */
export function validateVehicleData(data: {
  name: string;
  make?: string;
  model?: string;
  year?: number;
  fuelType?: string;
}): ValidationResult {
  const errors: Record<string, string> = {};

  // Validate required name
  const nameValidation = validateRequired(data.name, 'Vehicle name');
  if (!nameValidation.isValid) {
    errors.name = nameValidation.error!;
  } else {
    const lengthValidation = validateStringLength(data.name, 'Vehicle name', 1, 100);
    if (!lengthValidation.isValid) {
      errors.name = lengthValidation.error!;
    }
  }

  // Validate optional fields
  if (data.make) {
    const makeValidation = validateStringLength(data.make, 'Make', 0, 50);
    if (!makeValidation.isValid) {
      errors.make = makeValidation.error!;
    }
  }

  if (data.model) {
    const modelValidation = validateStringLength(data.model, 'Model', 0, 50);
    if (!modelValidation.isValid) {
      errors.model = modelValidation.error!;
    }
  }

  if (data.year) {
    const currentYear = new Date().getFullYear();
    const yearValidation = validateIntegerRange(data.year, 'Year', 1900, currentYear + 1);
    if (!yearValidation.isValid) {
      errors.year = yearValidation.error!;
    }
  }

  if (data.fuelType) {
    const fuelTypeValidation = validateStringLength(data.fuelType, 'Fuel type', 0, 20);
    if (!fuelTypeValidation.isValid) {
      errors.fuelType = fuelTypeValidation.error!;
    }
  }

  return {
    isValid: Object.keys(errors).length === 0,
    errors
  };
}

/**
 * Validate fuel entry data.
 */
export function validateFuelEntryData(data: {
  vehicleId: number;
  date: string;
  odometerReading: number;
  stationName: string;
  fuelBrand: string;
  fuelGrade: string;
  quantityLiters: number;
  totalAmount: number;
  notes?: string;
}): ValidationResult {
  const errors: Record<string, string> = {};

  // Validate required fields
  const vehicleIdValidation = validateRequired(data.vehicleId, 'Vehicle');
  if (!vehicleIdValidation.isValid) {
    errors.vehicleId = vehicleIdValidation.error!;
  }

  const dateValidation = validateDateNotFuture(data.date, 'Date');
  if (!dateValidation.isValid) {
    errors.date = dateValidation.error!;
  }

  const odometerValidation = validateIntegerRange(data.odometerReading, 'Odometer reading', 0);
  if (!odometerValidation.isValid) {
    errors.odometerReading = odometerValidation.error!;
  }

  const stationValidation = validateRequired(data.stationName, 'Station name');
  if (!stationValidation.isValid) {
    errors.stationName = stationValidation.error!;
  } else {
    const stationLengthValidation = validateStringLength(data.stationName, 'Station name', 1, 100);
    if (!stationLengthValidation.isValid) {
      errors.stationName = stationLengthValidation.error!;
    }
  }

  const brandValidation = validateRequired(data.fuelBrand, 'Fuel brand');
  if (!brandValidation.isValid) {
    errors.fuelBrand = brandValidation.error!;
  } else {
    const brandLengthValidation = validateStringLength(data.fuelBrand, 'Fuel brand', 1, 50);
    if (!brandLengthValidation.isValid) {
      errors.fuelBrand = brandLengthValidation.error!;
    }
  }

  const gradeValidation = validateRequired(data.fuelGrade, 'Fuel grade');
  if (!gradeValidation.isValid) {
    errors.fuelGrade = gradeValidation.error!;
  } else {
    const gradeLengthValidation = validateStringLength(data.fuelGrade, 'Fuel grade', 1, 30);
    if (!gradeLengthValidation.isValid) {
      errors.fuelGrade = gradeLengthValidation.error!;
    }
  }

  const quantityValidation = validatePositiveNumber(data.quantityLiters, 'Quantity');
  if (!quantityValidation.isValid) {
    errors.quantityLiters = quantityValidation.error!;
  }

  const amountValidation = validatePositiveNumber(data.totalAmount, 'Total amount');
  if (!amountValidation.isValid) {
    errors.totalAmount = amountValidation.error!;
  }

  // Validate optional notes
  if (data.notes) {
    const notesValidation = validateStringLength(data.notes, 'Notes', 0, 500);
    if (!notesValidation.isValid) {
      errors.notes = notesValidation.error!;
    }
  }

  return {
    isValid: Object.keys(errors).length === 0,
    errors
  };
}

/**
 * Validate user profile data.
 */
export function validateUserProfileData(data: {
  displayName?: string;
  preferredCurrency?: string;
  preferredDistanceUnit?: string;
  preferredVolumeUnit?: string;
  timezone?: string;
}): ValidationResult {
  const errors: Record<string, string> = {};

  if (data.displayName) {
    const nameValidation = validateStringLength(data.displayName, 'Display name', 0, 100);
    if (!nameValidation.isValid) {
      errors.displayName = nameValidation.error!;
    }
  }

  if (data.preferredCurrency) {
    if (data.preferredCurrency.length !== 3) {
      errors.preferredCurrency = 'Currency code must be 3 characters long';
    } else if (!/^[A-Z]{3}$/.test(data.preferredCurrency)) {
      errors.preferredCurrency = 'Invalid currency code format';
    }
  }

  if (data.preferredDistanceUnit) {
    if (!['km', 'mi'].includes(data.preferredDistanceUnit)) {
      errors.preferredDistanceUnit = 'Distance unit must be km or mi';
    }
  }

  if (data.preferredVolumeUnit) {
    if (!['L', 'gal'].includes(data.preferredVolumeUnit)) {
      errors.preferredVolumeUnit = 'Volume unit must be L or gal';
    }
  }

  if (data.timezone) {
    const timezoneValidation = validateStringLength(data.timezone, 'Timezone', 0, 50);
    if (!timezoneValidation.isValid) {
      errors.timezone = timezoneValidation.error!;
    }
  }

  return {
    isValid: Object.keys(errors).length === 0,
    errors
  };
}