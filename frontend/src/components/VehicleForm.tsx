/**
 * Vehicle form component for adding and editing vehicles.
 */
import React, { useState, useEffect } from 'react';
import { Vehicle, CreateVehicleRequest, UpdateVehicleRequest } from '../types/vehicle';

interface VehicleFormProps {
  vehicle?: Vehicle;
  onSubmit: (vehicleData: CreateVehicleRequest | UpdateVehicleRequest) => Promise<void>;
  onCancel: () => void;
  loading?: boolean;
}

const VehicleForm: React.FC<VehicleFormProps> = ({ 
  vehicle, 
  onSubmit, 
  onCancel, 
  loading = false 
}) => {
  const [formData, setFormData] = useState({
    name: '',
    make: '',
    model: '',
    year: '',
    fuelType: ''
  });

  const [errors, setErrors] = useState<Record<string, string>>({});

  useEffect(() => {
    if (vehicle) {
      setFormData({
        name: vehicle.name,
        make: vehicle.make || '',
        model: vehicle.model || '',
        year: vehicle.year ? vehicle.year.toString() : '',
        fuelType: vehicle.fuel_type || ''
      });
    }
  }, [vehicle]);

  const validateForm = (): boolean => {
    const newErrors: Record<string, string> = {};

    if (!formData.name.trim()) {
      newErrors.name = 'Vehicle name is required';
    } else if (formData.name.length > 100) {
      newErrors.name = 'Vehicle name must be 100 characters or less';
    }

    if (formData.make && formData.make.length > 50) {
      newErrors.make = 'Make must be 50 characters or less';
    }

    if (formData.model && formData.model.length > 50) {
      newErrors.model = 'Model must be 50 characters or less';
    }

    if (formData.year) {
      const yearNum = parseInt(formData.year);
      if (isNaN(yearNum) || yearNum < 1900 || yearNum > 2030) {
        newErrors.year = 'Year must be between 1900 and 2030';
      }
    }

    if (formData.fuelType && formData.fuelType.length > 20) {
      newErrors.fuelType = 'Fuel type must be 20 characters or less';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    const submitData: CreateVehicleRequest | UpdateVehicleRequest = {
      name: formData.name.trim(),
      make: formData.make.trim() || undefined,
      model: formData.model.trim() || undefined,
      year: formData.year ? parseInt(formData.year) : undefined,
      fuel_type: formData.fuelType.trim() || undefined
    };

    await onSubmit(submitData);
  };

  const handleInputChange = (field: string, value: string) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));
    
    // Clear error for this field when user starts typing
    if (errors[field]) {
      setErrors(prev => ({
        ...prev,
        [field]: ''
      }));
    }
  };

  return (
    <div className="bg-white shadow rounded-lg p-4 sm:p-6">
      <h3 className="text-lg font-medium text-gray-900 mb-4" id="vehicle-form-title">
        {vehicle ? 'Edit Vehicle' : 'Add New Vehicle'}
      </h3>

      <form onSubmit={handleSubmit} className="space-y-4 sm:space-y-6" aria-labelledby="vehicle-form-title">
        <div>
          <label htmlFor="name" className="block text-sm font-medium text-gray-700 mb-1">
            Vehicle Name *
          </label>
          <input
            type="text"
            id="name"
            required
            value={formData.name}
            onChange={(e) => handleInputChange('name', e.target.value)}
            className={`w-full px-3 py-2 border rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500 ${
              errors.name ? 'border-red-300' : 'border-gray-300'
            }`}
            placeholder="e.g., My Honda Civic"
          />
          {errors.name && (
            <p className="mt-1 text-sm text-red-600">{errors.name}</p>
          )}
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label htmlFor="make" className="block text-sm font-medium text-gray-700 mb-1">
              Make
            </label>
            <input
              type="text"
              id="make"
              name="make"
              value={formData.make}
              onChange={(e) => handleInputChange('make', e.target.value)}
              className={`w-full px-3 py-2 border rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500 focus:outline-none transition-colors ${
                errors.make ? 'border-red-300' : 'border-gray-300'
              }`}
              placeholder="e.g., Honda"
              aria-describedby={errors.make ? 'make-error' : undefined}
              aria-invalid={errors.make ? 'true' : 'false'}
            />
            {errors.make && (
              <p className="mt-1 text-sm text-red-600" id="make-error" role="alert">{errors.make}</p>
            )}
          </div>

          <div>
            <label htmlFor="model" className="block text-sm font-medium text-gray-700 mb-1">
              Model
            </label>
            <input
              type="text"
              id="model"
              name="model"
              value={formData.model}
              onChange={(e) => handleInputChange('model', e.target.value)}
              className={`w-full px-3 py-2 border rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500 focus:outline-none transition-colors ${
                errors.model ? 'border-red-300' : 'border-gray-300'
              }`}
              placeholder="e.g., Civic"
              aria-describedby={errors.model ? 'model-error' : undefined}
              aria-invalid={errors.model ? 'true' : 'false'}
            />
            {errors.model && (
              <p className="mt-1 text-sm text-red-600" id="model-error" role="alert">{errors.model}</p>
            )}
          </div>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label htmlFor="year" className="block text-sm font-medium text-gray-700 mb-1">
              Year
            </label>
            <input
              type="number"
              id="year"
              min="1900"
              max="2030"
              value={formData.year}
              onChange={(e) => handleInputChange('year', e.target.value)}
              className={`w-full px-3 py-2 border rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500 ${
                errors.year ? 'border-red-300' : 'border-gray-300'
              }`}
              placeholder="e.g., 2020"
            />
            {errors.year && (
              <p className="mt-1 text-sm text-red-600">{errors.year}</p>
            )}
          </div>

          <div>
            <label htmlFor="fuelType" className="block text-sm font-medium text-gray-700 mb-1">
              Fuel Type
            </label>
            <select
              id="fuelType"
              value={formData.fuelType}
              onChange={(e) => handleInputChange('fuelType', e.target.value)}
              className={`w-full px-3 py-2 border rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500 ${
                errors.fuelType ? 'border-red-300' : 'border-gray-300'
              }`}
            >
              <option value="">Select fuel type</option>
              <option value="Gasoline">Gasoline</option>
              <option value="Diesel">Diesel</option>
              <option value="Hybrid">Hybrid</option>
              <option value="Electric">Electric</option>
              <option value="E85">E85</option>
              <option value="Other">Other</option>
            </select>
            {errors.fuelType && (
              <p className="mt-1 text-sm text-red-600">{errors.fuelType}</p>
            )}
          </div>
        </div>

        <div className="flex flex-col sm:flex-row justify-end space-y-3 sm:space-y-0 sm:space-x-3 pt-4">
          <button
            type="button"
            onClick={onCancel}
            className="w-full sm:w-auto px-4 py-2 text-gray-700 bg-gray-100 hover:bg-gray-200 focus:bg-gray-200 rounded-md focus:ring-2 focus:ring-gray-500 focus:ring-offset-2 focus:outline-none transition-colors"
            aria-label="Cancel vehicle editing"
          >
            Cancel
          </button>
          <button
            type="submit"
            disabled={loading}
            className="w-full sm:w-auto px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:outline-none disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            aria-label={loading ? 'Saving vehicle' : (vehicle ? 'Update vehicle information' : 'Add new vehicle')}
          >
            {loading ? 'Saving...' : (vehicle ? 'Update Vehicle' : 'Add Vehicle')}
          </button>
        </div>
      </form>
    </div>
  );
};

export default VehicleForm;