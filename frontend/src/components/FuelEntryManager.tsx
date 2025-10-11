import { useState, useEffect } from 'react';
import { FuelEntryForm } from './FuelEntryForm';
import ConfirmDialog from './ConfirmDialog';
import { 
  FuelEntry, 
  FuelEntryCreate, 
  FuelEntryUpdate, 
  FuelEntryListResponse,
  FuelEntryFilters,
  createFuelEntry, 
  getFuelEntries, 
  updateFuelEntry, 
  deleteFuelEntry 
} from '../api/fuel-entries';
import { Vehicle } from '../types/vehicle';

interface FuelEntryManagerProps {
  vehicles: Vehicle[];
}

export function FuelEntryManager({ vehicles }: FuelEntryManagerProps) {
  const [entries, setEntries] = useState<FuelEntry[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showForm, setShowForm] = useState(false);
  const [editingEntry, setEditingEntry] = useState<FuelEntry | null>(null);
  const [formLoading, setFormLoading] = useState(false);
  const [deleteConfirm, setDeleteConfirm] = useState<FuelEntry | null>(null);
  
  // Pagination and filtering
  const [currentPage, setCurrentPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const [totalCount, setTotalCount] = useState(0);
  const [filters, setFilters] = useState<FuelEntryFilters>({
    page_size: 25,
    sort_by: 'date',
    sort_order: 'desc'
  });

  const loadEntries = async () => {
    try {
      setLoading(true);
      setError(null);
      
      const response: FuelEntryListResponse = await getFuelEntries({
        ...filters,
        page: currentPage
      });
      
      setEntries(response.entries);
      setTotalPages(response.total_pages);
      setTotalCount(response.total_count);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load fuel entries');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadEntries();
  }, [currentPage, filters]);

  const handleCreateEntry = async (data: FuelEntryCreate | FuelEntryUpdate) => {
    try {
      setFormLoading(true);
      await createFuelEntry(data as FuelEntryCreate);
      setShowForm(false);
      setCurrentPage(1); // Go to first page to see new entry
      await loadEntries();
    } catch (err) {
      throw err; // Let form handle the error
    } finally {
      setFormLoading(false);
    }
  };

  const handleUpdateEntry = async (data: FuelEntryCreate | FuelEntryUpdate) => {
    if (!editingEntry) return;
    
    try {
      setFormLoading(true);
      await updateFuelEntry(editingEntry.id, data as FuelEntryUpdate);
      setEditingEntry(null);
      await loadEntries();
    } catch (err) {
      throw err; // Let form handle the error
    } finally {
      setFormLoading(false);
    }
  };

  const handleDeleteEntry = async (entry: FuelEntry) => {
    try {
      await deleteFuelEntry(entry.id);
      setDeleteConfirm(null);
      await loadEntries();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete fuel entry');
    }
  };

  const handleFilterChange = (newFilters: Partial<FuelEntryFilters>) => {
    setFilters(prev => ({ ...prev, ...newFilters }));
    setCurrentPage(1);
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString();
  };

  const formatCurrency = (amount: string) => {
    return `$${parseFloat(amount).toFixed(2)}`;
  };

  const formatVolume = (liters: string) => {
    return `${parseFloat(liters).toFixed(1)}L`;
  };

  if (vehicles.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow-md p-6">
        <h2 className="text-xl font-semibold mb-4">Fuel Entries</h2>
        <div className="text-center py-8">
          <p className="text-gray-500 mb-4">You need to add a vehicle before you can record fuel entries.</p>
          <p className="text-sm text-gray-400">Go to the Vehicles section to add your first vehicle.</p>
        </div>
      </div>
    );
  }

  if (showForm || editingEntry) {
    return (
      <FuelEntryForm
        vehicles={vehicles}
        entry={editingEntry || undefined}
        onSubmit={editingEntry ? handleUpdateEntry : handleCreateEntry}
        onCancel={() => {
          setShowForm(false);
          setEditingEntry(null);
        }}
        isLoading={formLoading}
      />
    );
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="bg-white rounded-lg shadow-md p-6">
        <div className="flex justify-between items-center mb-4">
          <h2 className="text-xl font-semibold">Fuel Entries</h2>
          <div className="flex space-x-2">
            <button
              onClick={() => {
                setFilters({
                  page_size: 25,
                  sort_by: 'date',
                  sort_order: 'desc'
                });
                setCurrentPage(1);
              }}
              className="px-3 py-2 text-gray-600 bg-gray-100 rounded-md hover:bg-gray-200 focus:outline-none focus:ring-2 focus:ring-gray-500"
            >
              Clear Filters
            </button>
            <button
              onClick={() => setShowForm(true)}
              className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              Add Entry
            </button>
          </div>
        </div>

        {/* Filters */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Vehicle</label>
            <select
              value={filters.vehicle_id || ''}
              onChange={(e) => handleFilterChange({ vehicle_id: e.target.value ? Number(e.target.value) : undefined })}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <option value="">All Vehicles</option>
              {vehicles.map(vehicle => (
                <option key={vehicle.id} value={vehicle.id}>
                  {vehicle.name}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">From Date</label>
            <input
              type="date"
              value={filters.date_from || ''}
              onChange={(e) => handleFilterChange({ date_from: e.target.value || undefined })}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">To Date</label>
            <input
              type="date"
              value={filters.date_to || ''}
              onChange={(e) => handleFilterChange({ date_to: e.target.value || undefined })}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

        {/* Search */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Station</label>
            <input
              type="text"
              value={filters.station_name || ''}
              onChange={(e) => handleFilterChange({ station_name: e.target.value || undefined })}
              placeholder="Search by station name..."
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Brand</label>
            <input
              type="text"
              value={filters.fuel_brand || ''}
              onChange={(e) => handleFilterChange({ fuel_brand: e.target.value || undefined })}
              placeholder="Search by fuel brand..."
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Grade</label>
            <input
              type="text"
              value={filters.fuel_grade || ''}
              onChange={(e) => handleFilterChange({ fuel_grade: e.target.value || undefined })}
              placeholder="Search by fuel grade..."
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>
      </div>

      {/* Error Display */}
      {error && (
        <div className="bg-red-50 border border-red-200 rounded-md p-4">
          <p className="text-red-800">{error}</p>
        </div>
      )}

      {/* Entries List */}
      <div className="bg-white rounded-lg shadow-md">
        {loading ? (
          <div className="p-6 text-center">
            <p className="text-gray-500">Loading fuel entries...</p>
          </div>
        ) : entries.length === 0 ? (
          <div className="p-6 text-center">
            <p className="text-gray-500 mb-2">No fuel entries found.</p>
            <p className="text-sm text-gray-400">Add your first fuel entry to get started!</p>
          </div>
        ) : (
          <>
            {/* Desktop Table */}
            <div className="hidden md:block overflow-x-auto">
              <table className="w-full">
                <thead className="bg-gray-50">
                  <tr>
                    <th 
                      className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider cursor-pointer hover:bg-gray-100"
                      onClick={() => handleFilterChange({ 
                        sort_by: 'date', 
                        sort_order: filters.sort_by === 'date' && filters.sort_order === 'desc' ? 'asc' : 'desc' 
                      })}
                    >
                      Date {filters.sort_by === 'date' && (filters.sort_order === 'desc' ? '↓' : '↑')}
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Vehicle</th>
                    <th 
                      className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider cursor-pointer hover:bg-gray-100"
                      onClick={() => handleFilterChange({ 
                        sort_by: 'odometer_reading', 
                        sort_order: filters.sort_by === 'odometer_reading' && filters.sort_order === 'desc' ? 'asc' : 'desc' 
                      })}
                    >
                      Odometer {filters.sort_by === 'odometer_reading' && (filters.sort_order === 'desc' ? '↓' : '↑')}
                    </th>
                    <th 
                      className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider cursor-pointer hover:bg-gray-100"
                      onClick={() => handleFilterChange({ 
                        sort_by: 'station_name', 
                        sort_order: filters.sort_by === 'station_name' && filters.sort_order === 'desc' ? 'asc' : 'desc' 
                      })}
                    >
                      Station {filters.sort_by === 'station_name' && (filters.sort_order === 'desc' ? '↓' : '↑')}
                    </th>
                    <th 
                      className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider cursor-pointer hover:bg-gray-100"
                      onClick={() => handleFilterChange({ 
                        sort_by: 'fuel_brand', 
                        sort_order: filters.sort_by === 'fuel_brand' && filters.sort_order === 'desc' ? 'asc' : 'desc' 
                      })}
                    >
                      Brand/Grade {filters.sort_by === 'fuel_brand' && (filters.sort_order === 'desc' ? '↓' : '↑')}
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Quantity</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Total</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Unit Price</th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {entries.map((entry) => (
                    <tr key={entry.id} className="hover:bg-gray-50">
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {formatDate(entry.date)}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {entry.vehicle_name}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {entry.odometer_reading.toLocaleString()} km
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {entry.station_name}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {entry.fuel_brand} {entry.fuel_grade}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {formatVolume(entry.quantity_liters)}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {formatCurrency(entry.total_amount)}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {formatCurrency(entry.unit_price)}/L
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap text-sm font-medium space-x-2">
                        <button
                          onClick={() => setEditingEntry(entry)}
                          className="text-blue-600 hover:text-blue-900"
                        >
                          Edit
                        </button>
                        <button
                          onClick={() => setDeleteConfirm(entry)}
                          className="text-red-600 hover:text-red-900"
                        >
                          Delete
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            {/* Mobile Cards */}
            <div className="md:hidden divide-y divide-gray-200">
              {entries.map((entry) => (
                <div key={entry.id} className="p-4">
                  <div className="flex justify-between items-start mb-2">
                    <div>
                      <p className="font-medium text-gray-900">{formatDate(entry.date)}</p>
                      <p className="text-sm text-gray-500">{entry.vehicle_name}</p>
                    </div>
                    <div className="flex space-x-2">
                      <button
                        onClick={() => setEditingEntry(entry)}
                        className="text-blue-600 hover:text-blue-900 text-sm"
                      >
                        Edit
                      </button>
                      <button
                        onClick={() => setDeleteConfirm(entry)}
                        className="text-red-600 hover:text-red-900 text-sm"
                      >
                        Delete
                      </button>
                    </div>
                  </div>
                  
                  <div className="grid grid-cols-2 gap-2 text-sm">
                    <div>
                      <span className="text-gray-500">Station:</span> {entry.station_name}
                    </div>
                    <div>
                      <span className="text-gray-500">Odometer:</span> {entry.odometer_reading.toLocaleString()} km
                    </div>
                    <div>
                      <span className="text-gray-500">Fuel:</span> {entry.fuel_brand} {entry.fuel_grade}
                    </div>
                    <div>
                      <span className="text-gray-500">Quantity:</span> {formatVolume(entry.quantity_liters)}
                    </div>
                    <div>
                      <span className="text-gray-500">Total:</span> {formatCurrency(entry.total_amount)}
                    </div>
                    <div>
                      <span className="text-gray-500">Unit Price:</span> {formatCurrency(entry.unit_price)}/L
                    </div>
                  </div>
                  
                  {entry.notes && (
                    <div className="mt-2 text-sm text-gray-600">
                      <span className="text-gray-500">Notes:</span> {entry.notes}
                    </div>
                  )}
                </div>
              ))}
            </div>

            {/* Pagination */}
            {totalPages > 1 && (
              <div className="px-6 py-4 border-t border-gray-200 flex items-center justify-between">
                <div className="text-sm text-gray-500">
                  Showing {((currentPage - 1) * (filters.page_size || 25)) + 1} to {Math.min(currentPage * (filters.page_size || 25), totalCount)} of {totalCount} entries
                </div>
                <div className="flex space-x-2">
                  <button
                    onClick={() => setCurrentPage(prev => Math.max(1, prev - 1))}
                    disabled={currentPage === 1}
                    className="px-3 py-1 border border-gray-300 rounded-md text-sm disabled:opacity-50 disabled:cursor-not-allowed hover:bg-gray-50"
                  >
                    Previous
                  </button>
                  <span className="px-3 py-1 text-sm text-gray-700">
                    Page {currentPage} of {totalPages}
                  </span>
                  <button
                    onClick={() => setCurrentPage(prev => Math.min(totalPages, prev + 1))}
                    disabled={currentPage === totalPages}
                    className="px-3 py-1 border border-gray-300 rounded-md text-sm disabled:opacity-50 disabled:cursor-not-allowed hover:bg-gray-50"
                  >
                    Next
                  </button>
                </div>
              </div>
            )}
          </>
        )}
      </div>

      {/* Delete Confirmation Dialog */}
      <ConfirmDialog
        isOpen={!!deleteConfirm}
        title="Delete Fuel Entry"
        message={deleteConfirm ? `Are you sure you want to delete the fuel entry from ${formatDate(deleteConfirm.date)} at ${deleteConfirm.station_name}? This action cannot be undone.` : ''}
        onConfirm={() => deleteConfirm && handleDeleteEntry(deleteConfirm)}
        onCancel={() => setDeleteConfirm(null)}
        variant="danger"
      />
    </div>
  );
}