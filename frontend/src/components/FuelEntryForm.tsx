import React, { useState, useEffect } from 'react';
import { FuelEntry, FuelEntryCreate, FuelEntryUpdate } from '../api/fuel-entries';
import { Vehicle } from '../types/vehicle';
import { detectFormChanges, FuelEntryFormData } from '../utils/changeDetection';
import { ApiClientError, isValidationError } from '../api/client';
import { NumberFormatter } from '../utils/conversions';

interface FuelEntryFormProps {
  vehicles: Vehicle[];
  entry?: FuelEntry;
  onSubmit: (data: FuelEntryCreate | FuelEntryUpdate) => Promise<void>;
  onCancel: () => void;
  isLoading?: boolean;
}

export function FuelEntryForm({ vehicles, entry, onSubmit, onCancel, isLoading = false }: FuelEntryFormProps) {
  const [formData, setFormData] = useState<FuelEntryFormData>({
    vehicle_id: entry?.vehicle_id || (vehicles[0]?.id || 0),
    date: entry?.date || new Date().toISOString().split('T')[0],
    odometer_reading: entry?.odometer_reading || 0,
    station_name: entry?.station_name || '',
    fuel_brand: entry?.fuel_brand || '',
    fuel_grade: entry?.fuel_grade || '',
    quantity_liters: entry?.quantity_liters || '',
    total_amount: entry?.total_amount || '',
    notes: entry?.notes || '',
  });

  // Store original entry data for change detection
  const [originalEntry, setOriginalEntry] = useState<FuelEntry | null>(entry || null);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [serverErrors, setServerErrors] = useState<Record<string, string>>({});
  const [unitPrice, setUnitPrice] = useState<string>('');

  // Update original entry when entry prop changes (for edit mode)
  useEffect(() => {
    if (entry) {
      setOriginalEntry(entry);
    }
  }, [entry]);

  // Calculate unit price when quantity or total amount changes
  useEffect(() => {
    const quantity = parseFloat(formData.quantity_liters);
    const total = parseFloat(formData.total_amount);
    
    if (quantity > 0 && total > 0) {
      const price = total / quantity;
      setUnitPrice(price.toFixed(2));
    } else {
      setUnitPrice('');
    }
  }, [formData.quantity_liters, formData.total_amount]);

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
    
    // Clear errors when user starts typing
    if (errors[name]) {
      setErrors(prev => ({ ...prev, [name]: '' }));
    }
    if (serverErrors[name]) {
      setServerErrors(prev => ({ ...prev, [name]: '' }));
    }
  };

  // Helper function to get error message for a field
  const getFieldError = (fieldName: string): string => {
    return errors[fieldName] || serverErrors[fieldName] || '';
  };

  const validateForm = (): boolean => {
    const newErrors: Record<string, string> = {};

    if (!formData.vehicle_id) {
      newErrors.vehicle_id = 'Please select a vehicle';
    }

    if (!formData.date) {
      newErrors.date = 'Date is required';
    } else {
      const entryDate = new Date(formData.date);
      const today = new Date();
      today.setHours(23, 59, 59, 999); // End of today
      
      if (entryDate > today) {
        newErrors.date = 'Entry date cannot be in the future';
      }
    }

    if (!formData.odometer_reading || formData.odometer_reading <= 0) {
      newErrors.odometer_reading = 'Odometer reading must be greater than 0';
    }

    if (!formData.station_name.trim()) {
      newErrors.station_name = 'Station name is required';
    }

    if (!formData.fuel_brand.trim()) {
      newErrors.fuel_brand = 'Fuel brand is required';
    }

    if (!formData.fuel_grade.trim()) {
      newErrors.fuel_grade = 'Fuel grade is required';
    }

    const quantity = parseFloat(formData.quantity_liters);
    if (!formData.quantity_liters || isNaN(quantity) || quantity <= 0) {
      newErrors.quantity_liters = 'Quantity must be greater than 0';
    }

    const total = parseFloat(formData.total_amount);
    if (!formData.total_amount || isNaN(total) || total <= 0) {
      newErrors.total_amount = 'Total amount must be greater than 0';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    try {
      // Clear any previous server errors
      setServerErrors({});
      
      let submitData: FuelEntryCreate | FuelEntryUpdate;

      if (originalEntry) {
        // Edit mode: detect changes and send only modified fields
        const changes = detectFormChanges(originalEntry, formData);
        
        // If no changes detected, don't submit
        if (Object.keys(changes).length === 0) {
          // Optionally show a message that no changes were made
          console.log('No changes detected, skipping update');
          onCancel(); // Close the form since no changes were made
          return;
        }
        
        submitData = changes;
      } else {
        // Create mode: send all required fields
        submitData = {
          vehicle_id: Number(formData.vehicle_id),
          date: formData.date,
          odometer_reading: Number(formData.odometer_reading),
          station_name: formData.station_name,
          fuel_brand: formData.fuel_brand,
          fuel_grade: formData.fuel_grade,
          quantity_liters: formData.quantity_liters,
          total_amount: formData.total_amount,
          notes: formData.notes || undefined,
        };
      }

      await onSubmit(submitData);
    } catch (error) {
      console.error('Form submission error:', error);
      
      // Parse server validation errors
      if (error instanceof ApiClientError && isValidationError(error)) {
        const validationErrors = error.apiError.details?.errors || [];
        const newServerErrors: Record<string, string> = {};
        
        validationErrors.forEach((err: any) => {
          if (err.field && err.message) {
            // Map API field names to form field names
            let fieldName = err.field;
            
            // Handle nested field names like "body -> date" -> "date"
            if (fieldName.includes(' -> ')) {
              fieldName = fieldName.split(' -> ').pop() || fieldName;
            }
            
            // Provide user-friendly error messages
            let userMessage = err.message;
            
            // Map technical error messages to user-friendly ones
            switch (err.message) {
              case 'Input should be None':
                if (fieldName === 'date') {
                  userMessage = 'Please select a valid date';
                } else {
                  userMessage = 'This field should be empty';
                }
                break;
              case 'Field required':
                userMessage = 'This field is required';
                break;
              case 'Input should be a valid number':
                userMessage = 'Please enter a valid number';
                break;
              case 'Input should be a valid decimal':
                userMessage = 'Please enter a valid decimal number';
                break;
              case 'String should have at most 100 characters':
                userMessage = 'Maximum 100 characters allowed';
                break;
              case 'String should have at most 50 characters':
                userMessage = 'Maximum 50 characters allowed';
                break;
              case 'String should have at most 30 characters':
                userMessage = 'Maximum 30 characters allowed';
                break;
              case 'String should have at most 1000 characters':
                userMessage = 'Maximum 1000 characters allowed';
                break;
              default:
                // Keep the original message if we don't have a mapping
                userMessage = err.message;
            }
            
            newServerErrors[fieldName] = userMessage;
          }
        });
        
        setServerErrors(newServerErrors);
      } else {
        // Generic error handling for non-validation errors
        setServerErrors({ general: error instanceof Error ? error.message : 'An unexpected error occurred' });
      }
    }
  };



  return (
    <div className="bg-white rounded-lg shadow-md p-4 sm:p-6">
      <h2 className="text-xl font-semibold mb-6" id="fuel-entry-form-title">
        {entry ? 'Edit Fuel Entry' : 'Add Fuel Entry'}
      </h2>

      {/* General Error Display */}
      {serverErrors.general && (
        <div className="bg-red-50 border border-red-200 rounded-md p-4 mb-4" role="alert" aria-live="polite">
          <p className="text-red-800">{serverErrors.general}</p>
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4 sm:space-y-6" aria-labelledby="fuel-entry-form-title">
        {/* Vehicle Selection */}
        <div>
          <label htmlFor="vehicle_id" className="block text-sm font-medium text-gray-700 mb-1">
            Vehicle
          </label>
          <select
            id="vehicle_id"
            name="vehicle_id"
            value={formData.vehicle_id}
            onChange={handleInputChange}
            className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
              getFieldError('vehicle_id') ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
          >
            <option value="">Select a vehicle</option>
            {vehicles.map(vehicle => (
              <option key={vehicle.id} value={vehicle.id}>
                {vehicle.name} {vehicle.make && vehicle.model && `(${vehicle.make} ${vehicle.model})`}
              </option>
            ))}
          </select>
          {getFieldError('vehicle_id') && <p className="text-red-500 text-sm mt-1">{getFieldError('vehicle_id')}</p>}
        </div>

        {/* Date */}
        <div>
          <label htmlFor="date" className="block text-sm font-medium text-gray-700 mb-1">
            Date
          </label>
          <input
            type="date"
            id="date"
            name="date"
            value={formData.date}
            onChange={handleInputChange}
            max={new Date().toISOString().split('T')[0]}
            className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
              getFieldError('date') ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
          />
          {getFieldError('date') && <p className="text-red-500 text-sm mt-1">{getFieldError('date')}</p>}
        </div>

        {/* Odometer Reading */}
        <div>
          <label htmlFor="odometer_reading" className="block text-sm font-medium text-gray-700 mb-1">
            Odometer Reading (km)
          </label>
          <input
            type="number"
            id="odometer_reading"
            name="odometer_reading"
            value={formData.odometer_reading}
            onChange={handleInputChange}
            min="1"
            step="1"
            className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
              getFieldError('odometer_reading') ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
          />
          {getFieldError('odometer_reading') && <p className="text-red-500 text-sm mt-1">{getFieldError('odometer_reading')}</p>}
        </div>

        {/* Station Name */}
        <div>
          <label htmlFor="station_name" className="block text-sm font-medium text-gray-700 mb-1">
            Station Name
          </label>
          <input
            type="text"
            id="station_name"
            name="station_name"
            value={formData.station_name}
            onChange={handleInputChange}
            maxLength={100}
            className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
              getFieldError('station_name') ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
            placeholder="e.g., Shell Station"
          />
          {getFieldError('station_name') && <p className="text-red-500 text-sm mt-1">{getFieldError('station_name')}</p>}
        </div>

        {/* Fuel Brand */}
        <div>
          <label htmlFor="fuel_brand" className="block text-sm font-medium text-gray-700 mb-1">
            Fuel Brand
          </label>
          <input
            type="text"
            id="fuel_brand"
            name="fuel_brand"
            value={formData.fuel_brand}
            onChange={handleInputChange}
            maxLength={50}
            className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
              getFieldError('fuel_brand') ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
            placeholder="e.g., Shell, BP, Exxon"
          />
          {getFieldError('fuel_brand') && <p className="text-red-500 text-sm mt-1">{getFieldError('fuel_brand')}</p>}
        </div>

        {/* Fuel Grade */}
        <div>
          <label htmlFor="fuel_grade" className="block text-sm font-medium text-gray-700 mb-1">
            Fuel Grade
          </label>
          <input
            type="text"
            id="fuel_grade"
            name="fuel_grade"
            value={formData.fuel_grade}
            onChange={handleInputChange}
            maxLength={30}
            className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
              getFieldError('fuel_grade') ? 'border-red-500' : 'border-gray-300'
            }`}
            disabled={isLoading}
            placeholder="e.g., Regular, Premium, Diesel"
          />
          {getFieldError('fuel_grade') && <p className="text-red-500 text-sm mt-1">{getFieldError('fuel_grade')}</p>}
        </div>

        {/* Quantity and Total Amount Row */}
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          {/* Quantity */}
          <div>
            <label htmlFor="quantity_liters" className="block text-sm font-medium text-gray-700 mb-1">
              Quantity (L)
            </label>
            <input
              type="number"
              id="quantity_liters"
              name="quantity_liters"
              value={formData.quantity_liters}
              onChange={handleInputChange}
              min="0.001"
              step="0.001"
              className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
                getFieldError('quantity_liters') ? 'border-red-500' : 'border-gray-300'
              }`}
              disabled={isLoading}
              placeholder="40.5"
            />
            {getFieldError('quantity_liters') && <p className="text-red-500 text-sm mt-1">{getFieldError('quantity_liters')}</p>}
          </div>

          {/* Total Amount */}
          <div>
            <label htmlFor="total_amount" className="block text-sm font-medium text-gray-700 mb-1">
              Total Amount ($)
            </label>
            <input
              type="number"
              id="total_amount"
              name="total_amount"
              value={formData.total_amount}
              onChange={handleInputChange}
              min="0.01"
              step="0.01"
              className={`w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 ${
                getFieldError('total_amount') ? 'border-red-500' : 'border-gray-300'
              }`}
              disabled={isLoading}
              placeholder="65.50"
            />
            {getFieldError('total_amount') && <p className="text-red-500 text-sm mt-1">{getFieldError('total_amount')}</p>}
          </div>
        </div>

        {/* Unit Price Display */}
        {unitPrice && (
          <div className="bg-gray-50 p-3 rounded-md">
            <p className="text-sm text-gray-600">
              <span className="font-medium">Unit Price:</span> {NumberFormatter.formatCurrency(parseFloat(unitPrice))}/L
            </p>
          </div>
        )}

        {/* Notes */}
        <div>
          <label htmlFor="notes" className="block text-sm font-medium text-gray-700 mb-1">
            Notes (Optional)
          </label>
          <textarea
            id="notes"
            name="notes"
            value={formData.notes}
            onChange={handleInputChange}
            rows={3}
            maxLength={1000}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            disabled={isLoading}
            placeholder="Any additional notes about this fill-up..."
          />
        </div>

        {/* Form Actions */}
        <div className="flex flex-col sm:flex-row justify-end space-y-3 sm:space-y-0 sm:space-x-3 pt-4">
          <button
            type="button"
            onClick={onCancel}
            className="w-full sm:w-auto px-4 py-2 text-gray-700 bg-gray-200 rounded-md hover:bg-gray-300 focus:outline-none focus:ring-2 focus:ring-gray-500 focus:ring-offset-2 disabled:opacity-50 transition-colors"
            disabled={isLoading}
            aria-label="Cancel editing fuel entry"
          >
            Cancel
          </button>
          <button
            type="submit"
            className="w-full sm:w-auto px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            disabled={isLoading}
            aria-label={isLoading ? 'Saving fuel entry' : (entry ? 'Update fuel entry' : 'Add fuel entry')}
          >
            {isLoading ? 'Saving...' : (entry ? 'Update Entry' : 'Add Entry')}
          </button>
        </div>
      </form>
    </div>
  );
}