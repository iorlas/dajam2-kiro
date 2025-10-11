/**
 * Vehicle management component with list, add, edit, and delete functionality.
 */
import React, { useState, useEffect } from 'react';
import { Vehicle, CreateVehicleRequest, UpdateVehicleRequest } from '../types/vehicle';
import { getVehicles, createVehicle, updateVehicle, deleteVehicle } from '../api/vehicles';
import VehicleForm from './VehicleForm';
import ConfirmDialog from './ConfirmDialog';
import useAuthErrorHandler from '../hooks/useAuthErrorHandler';

const VehicleManager: React.FC = () => {
  const [vehicles, setVehicles] = useState<Vehicle[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showForm, setShowForm] = useState(false);
  const [editingVehicle, setEditingVehicle] = useState<Vehicle | null>(null);
  const [formLoading, setFormLoading] = useState(false);
  const handleAuthError = useAuthErrorHandler();
  
  // Delete confirmation state
  const [deleteConfirm, setDeleteConfirm] = useState<{
    isOpen: boolean;
    vehicle: Vehicle | null;
    loading: boolean;
  }>({
    isOpen: false,
    vehicle: null,
    loading: false
  });

  useEffect(() => {
    loadVehicles();
  }, []);

  const loadVehicles = async () => {
    try {
      setLoading(true);
      setError(null);
      const vehicleList = await getVehicles();
      setVehicles(vehicleList);
    } catch (err) {
      if (!handleAuthError(err)) {
        setError(err instanceof Error ? err.message : 'Failed to load vehicles');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleAddVehicle = () => {
    setEditingVehicle(null);
    setShowForm(true);
  };

  const handleEditVehicle = (vehicle: Vehicle) => {
    setEditingVehicle(vehicle);
    setShowForm(true);
  };

  const handleFormSubmit = async (vehicleData: CreateVehicleRequest | UpdateVehicleRequest) => {
    try {
      setFormLoading(true);
      setError(null);

      if (editingVehicle) {
        // Update existing vehicle
        const updatedVehicle = await updateVehicle(editingVehicle.id, vehicleData);
        setVehicles(prev => prev.map(v => v.id === updatedVehicle.id ? updatedVehicle : v));
      } else {
        // Create new vehicle
        const newVehicle = await createVehicle(vehicleData as CreateVehicleRequest);
        setVehicles(prev => [...prev, newVehicle]);
      }

      setShowForm(false);
      setEditingVehicle(null);
    } catch (err) {
      if (!handleAuthError(err)) {
        setError(err instanceof Error ? err.message : 'Failed to save vehicle');
      }
    } finally {
      setFormLoading(false);
    }
  };

  const handleFormCancel = () => {
    setShowForm(false);
    setEditingVehicle(null);
    setError(null);
  };

  const handleDeleteClick = (vehicle: Vehicle) => {
    setDeleteConfirm({
      isOpen: true,
      vehicle,
      loading: false
    });
  };

  const handleDeleteConfirm = async () => {
    if (!deleteConfirm.vehicle) return;

    try {
      setDeleteConfirm(prev => ({ ...prev, loading: true }));
      setError(null);

      const result = await deleteVehicle(deleteConfirm.vehicle.id);
      
      // Remove vehicle from list
      setVehicles(prev => prev.filter(v => v.id !== deleteConfirm.vehicle!.id));
      
      // Show success message if fuel entries were deleted
      if (result.deletedFuelEntries > 0) {
        // You could show a toast notification here
        console.log(`Vehicle deleted along with ${result.deletedFuelEntries} fuel entries`);
      }

      setDeleteConfirm({ isOpen: false, vehicle: null, loading: false });
    } catch (err) {
      if (!handleAuthError(err)) {
        setError(err instanceof Error ? err.message : 'Failed to delete vehicle');
      }
      setDeleteConfirm(prev => ({ ...prev, loading: false }));
    }
  };

  const handleDeleteCancel = () => {
    setDeleteConfirm({ isOpen: false, vehicle: null, loading: false });
  };

  const formatVehicleDisplay = (vehicle: Vehicle): string => {
    const parts = [vehicle.name];
    if (vehicle.year) parts.push(vehicle.year.toString());
    if (vehicle.make) parts.push(vehicle.make);
    if (vehicle.model) parts.push(vehicle.model);
    return parts.join(' ');
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center py-8" role="status" aria-label="Loading vehicles">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600" aria-hidden="true"></div>
        <span className="ml-2 text-gray-600">Loading vehicles...</span>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
        <h2 className="text-2xl font-bold text-gray-900">My Vehicles</h2>
        <button
          onClick={handleAddVehicle}
          className="w-full sm:w-auto px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 focus:outline-none transition-colors"
          aria-label="Add a new vehicle"
        >
          Add Vehicle
        </button>
      </div>

      {error && (
        <div className="p-4 bg-red-50 border border-red-200 rounded-md" role="alert" aria-live="polite">
          <p className="text-red-800">{error}</p>
        </div>
      )}

      {showForm && (
        <VehicleForm
          vehicle={editingVehicle || undefined}
          onSubmit={handleFormSubmit}
          onCancel={handleFormCancel}
          loading={formLoading}
        />
      )}

      {vehicles.length === 0 && !showForm ? (
        <div className="text-center py-12" role="region" aria-labelledby="no-vehicles-heading">
          <div className="mx-auto h-12 w-12 text-gray-400" aria-hidden="true">
            <svg fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path
                strokeLinecap="round"
                strokeLinejoin="round"
                strokeWidth={2}
                d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
              />
            </svg>
          </div>
          <h3 id="no-vehicles-heading" className="mt-2 text-sm font-medium text-gray-900">No vehicles</h3>
          <p className="mt-1 text-sm text-gray-500">
            Get started by adding your first vehicle.
          </p>
          <div className="mt-6">
            <button
              onClick={handleAddVehicle}
              className="inline-flex items-center px-4 py-2 border border-transparent shadow-sm text-sm font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 transition-colors"
              aria-label="Add your first vehicle"
            >
              Add Vehicle
            </button>
          </div>
        </div>
      ) : (
        <div className="bg-white shadow overflow-hidden sm:rounded-md">
          <ul className="divide-y divide-gray-200" role="list" aria-label="Vehicle list">
            {vehicles.map((vehicle) => (
              <li key={vehicle.id}>
                <div className="px-4 py-4 flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center">
                      <div className="flex-shrink-0">
                        <div className="h-10 w-10 rounded-full bg-blue-100 flex items-center justify-center" aria-hidden="true">
                          <svg className="h-6 w-6 text-blue-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                            <path
                              strokeLinecap="round"
                              strokeLinejoin="round"
                              strokeWidth={2}
                              d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16"
                            />
                          </svg>
                        </div>
                      </div>
                      <div className="ml-4 min-w-0 flex-1">
                        <div className="text-sm font-medium text-gray-900 truncate">
                          {formatVehicleDisplay(vehicle)}
                        </div>
                        <div className="text-sm text-gray-500">
                          {vehicle.fuel_type && (
                            <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800">
                              {vehicle.fuel_type}
                            </span>
                          )}
                        </div>
                      </div>
                    </div>
                  </div>
                  <div className="flex items-center space-x-2 sm:space-x-3">
                    <button
                      onClick={() => handleEditVehicle(vehicle)}
                      className="text-blue-600 hover:text-blue-900 focus:text-blue-900 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 rounded-md px-2 py-1 transition-colors"
                      aria-label={`Edit vehicle ${vehicle.name}`}
                    >
                      Edit
                    </button>
                    <button
                      onClick={() => handleDeleteClick(vehicle)}
                      className="text-red-600 hover:text-red-900 focus:text-red-900 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-offset-2 rounded-md px-2 py-1 transition-colors"
                      aria-label={`Delete vehicle ${vehicle.name}`}
                    >
                      Delete
                    </button>
                  </div>
                </div>
              </li>
            ))}
          </ul>
        </div>
      )}

      <ConfirmDialog
        isOpen={deleteConfirm.isOpen}
        title="Delete Vehicle"
        message={`Are you sure you want to delete "${deleteConfirm.vehicle?.name}"? This will also delete all associated fuel entries and cannot be undone.`}
        confirmText="Delete"
        cancelText="Cancel"
        onConfirm={handleDeleteConfirm}
        onCancel={handleDeleteCancel}
        loading={deleteConfirm.loading}
        variant="danger"
      />
    </div>
  );
};

export default VehicleManager;