/**
 * Vehicles page - main page for vehicle management.
 */
import React from 'react';
import VehicleManager from '../components/VehicleManager';

const Vehicles: React.FC = () => {
  return (
    <div className="space-y-6">
      <div className="bg-white shadow rounded-lg p-6">
        <div className="border-b border-gray-200 pb-4 mb-6">
          <h1 className="text-3xl font-bold text-gray-900">Vehicle Management</h1>
          <p className="mt-2 text-gray-600">
            Manage your vehicles, add new ones, and keep track of your fleet.
          </p>
        </div>
        
        <VehicleManager />
      </div>
    </div>
  );
};

export default Vehicles;