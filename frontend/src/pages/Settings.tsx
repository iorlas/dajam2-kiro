/**
 * Settings page component for user profile and preferences management.
 */
import React, { useState, useEffect } from 'react';
import { UpdateUserProfileRequest } from '../types/user';
import { updateProfile, deleteProfile, exportProfileData } from '../api/profile';
import { getUserDisplayValues } from '../utils/conversions';
import { useAuth } from '../contexts/AuthContext';
import { useError } from '../components/ErrorProvider';

interface SettingsProps {}

const Settings: React.FC<SettingsProps> = () => {
  const { user, refreshUser, logout } = useAuth();
  const { addError } = useError();
  const [saving, setSaving] = useState(false);
  const [success, setSuccess] = useState<string | null>(null);
  const [showDeleteConfirm, setShowDeleteConfirm] = useState(false);

  // Form state
  const [formData, setFormData] = useState<UpdateUserProfileRequest>({});

  // Preview values for unit conversions
  const previewValues = {
    distance: 100, // 100 km or miles
    volume: 50, // 50 L or gallons
    consumption: 8.5, // L/100km
    unitPrice: 1.45, // price per liter
    costPerDistance: 0.12 // cost per km
  };

  useEffect(() => {
    if (user) {
      setFormData({
        displayName: user.displayName,
        preferredCurrency: user.preferredCurrency,
        preferredDistanceUnit: user.preferredDistanceUnit,
        preferredVolumeUnit: user.preferredVolumeUnit,
        timezone: user.timezone
      });
    }
  }, [user]);



  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    try {
      setSaving(true);
      setSuccess(null);

      await updateProfile(formData);
      await refreshUser(); // Refresh user data in context
      setSuccess('Settings saved successfully');
    } catch (err) {
      addError(err);
    } finally {
      setSaving(false);
    }
  };

  const handleInputChange = (field: keyof UpdateUserProfileRequest, value: string) => {
    setFormData(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const handleDeleteAccount = async () => {
    try {
      await deleteProfile();
      logout();
      setShowDeleteConfirm(false);
    } catch (err) {
      addError(err);
    }
  };

  const handleExportData = async () => {
    try {
      const blob = await exportProfileData();
      
      // Create and download CSV file
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `fuel-tracker-data-${new Date().toISOString().split('T')[0]}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
      
      setSuccess('Data exported successfully');
    } catch (err) {
      addError(err);
    }
  };

  // Get preview values in current form preferences
  const getPreviewDisplays = () => {
    const currentPrefs = {
      preferredCurrency: formData.preferredCurrency || 'USD',
      preferredDistanceUnit: (formData.preferredDistanceUnit || 'km') as 'km' | 'mi',
      preferredVolumeUnit: (formData.preferredVolumeUnit || 'L') as 'L' | 'gal'
    };

    return {
      distance: getUserDisplayValues(previewValues.distance, 'distance', currentPrefs),
      volume: getUserDisplayValues(previewValues.volume, 'volume', currentPrefs),
      consumption: getUserDisplayValues(previewValues.consumption, 'consumption', currentPrefs),
      unitPrice: getUserDisplayValues(previewValues.unitPrice, 'unit_price', currentPrefs),
      costPerDistance: getUserDisplayValues(previewValues.costPerDistance, 'cost_per_distance', currentPrefs)
    };
  };

  if (!user) {
    return (
      <div className="flex justify-center items-center min-h-64">
        <div className="text-red-600">Failed to load user profile</div>
      </div>
    );
  }

  const previews = getPreviewDisplays();

  return (
    <div className="max-w-4xl mx-auto p-6">
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Settings</h1>

      {success && (
        <div className="mb-6 p-4 bg-green-50 border border-green-200 rounded-md">
          <p className="text-green-800">{success}</p>
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-8">
        {/* Profile Information */}
        <div className="bg-white shadow rounded-lg p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Profile Information</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label htmlFor="email" className="block text-sm font-medium text-gray-700 mb-2">
                Email
              </label>
              <input
                type="email"
                id="email"
                value={user.email}
                disabled
                className="w-full px-3 py-2 border border-gray-300 rounded-md bg-gray-50 text-gray-500"
              />
              <p className="mt-1 text-sm text-gray-500">Email cannot be changed</p>
            </div>

            <div>
              <label htmlFor="displayName" className="block text-sm font-medium text-gray-700 mb-2">
                Display Name
              </label>
              <input
                type="text"
                id="displayName"
                value={formData.displayName || ''}
                onChange={(e) => handleInputChange('displayName', e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
                placeholder="Enter your display name"
              />
            </div>
          </div>
        </div>

        {/* Unit Preferences */}
        <div className="bg-white shadow rounded-lg p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Unit Preferences</h2>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div>
              <label htmlFor="currency" className="block text-sm font-medium text-gray-700 mb-2">
                Currency
              </label>
              <select
                id="currency"
                value={formData.preferredCurrency || 'USD'}
                onChange={(e) => handleInputChange('preferredCurrency', e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              >
                <option value="USD">USD ($)</option>
                <option value="EUR">EUR (€)</option>
                <option value="GBP">GBP (£)</option>
                <option value="CAD">CAD (C$)</option>
                <option value="AUD">AUD (A$)</option>
                <option value="JPY">JPY (¥)</option>
              </select>
            </div>

            <div>
              <label htmlFor="distanceUnit" className="block text-sm font-medium text-gray-700 mb-2">
                Distance Unit
              </label>
              <select
                id="distanceUnit"
                value={formData.preferredDistanceUnit || 'km'}
                onChange={(e) => handleInputChange('preferredDistanceUnit', e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              >
                <option value="km">Kilometers (km)</option>
                <option value="mi">Miles (mi)</option>
              </select>
            </div>

            <div>
              <label htmlFor="volumeUnit" className="block text-sm font-medium text-gray-700 mb-2">
                Volume Unit
              </label>
              <select
                id="volumeUnit"
                value={formData.preferredVolumeUnit || 'L'}
                onChange={(e) => handleInputChange('preferredVolumeUnit', e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              >
                <option value="L">Liters (L)</option>
                <option value="gal">Gallons (gal)</option>
              </select>
            </div>
          </div>

          <div className="mt-4">
            <label htmlFor="timezone" className="block text-sm font-medium text-gray-700 mb-2">
              Timezone (Optional)
            </label>
            <input
              type="text"
              id="timezone"
              value={formData.timezone || ''}
              onChange={(e) => handleInputChange('timezone', e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-blue-500"
              placeholder="e.g., America/New_York, Europe/London"
            />
          </div>
        </div>

        {/* Unit Conversion Preview */}
        <div className="bg-white shadow rounded-lg p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Preview</h2>
          <p className="text-sm text-gray-600 mb-4">
            See how your data will be displayed with the selected units:
          </p>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            <div className="p-3 bg-gray-50 rounded-md">
              <div className="text-sm font-medium text-gray-700">Distance</div>
              <div className="text-lg text-gray-900">{previews.distance.display}</div>
            </div>
            
            <div className="p-3 bg-gray-50 rounded-md">
              <div className="text-sm font-medium text-gray-700">Volume</div>
              <div className="text-lg text-gray-900">{previews.volume.display}</div>
            </div>
            
            <div className="p-3 bg-gray-50 rounded-md">
              <div className="text-sm font-medium text-gray-700">Fuel Efficiency</div>
              <div className="text-lg text-gray-900">{previews.consumption.display}</div>
            </div>
            
            <div className="p-3 bg-gray-50 rounded-md">
              <div className="text-sm font-medium text-gray-700">Fuel Price</div>
              <div className="text-lg text-gray-900">{previews.unitPrice.display}</div>
            </div>
            
            <div className="p-3 bg-gray-50 rounded-md">
              <div className="text-sm font-medium text-gray-700">Cost per Distance</div>
              <div className="text-lg text-gray-900">{previews.costPerDistance.display}</div>
            </div>
          </div>
        </div>

        {/* Save Button */}
        <div className="flex justify-end">
          <button
            type="submit"
            disabled={saving}
            className="px-6 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {saving ? 'Saving...' : 'Save Settings'}
          </button>
        </div>
      </form>

      {/* Data Management */}
      <div className="mt-8 bg-white shadow rounded-lg p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Data Management</h2>
        
        <div className="space-y-4">
          <div>
            <button
              onClick={handleExportData}
              className="px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700 focus:ring-2 focus:ring-green-500 focus:ring-offset-2"
            >
              Export My Data
            </button>
            <p className="mt-1 text-sm text-gray-500">
              Download all your data in CSV format
            </p>
          </div>

          <div>
            <button
              onClick={() => setShowDeleteConfirm(true)}
              className="px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700 focus:ring-2 focus:ring-red-500 focus:ring-offset-2"
            >
              Delete Account
            </button>
            <p className="mt-1 text-sm text-gray-500">
              Permanently delete your account and all data
            </p>
          </div>
        </div>
      </div>

      {/* Delete Confirmation Modal */}
      {showDeleteConfirm && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 max-w-md w-full mx-4">
            <div className="flex items-center mb-4">
              <div className="flex-shrink-0">
                <svg className="h-6 w-6 text-red-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L4.082 16.5c-.77.833.192 2.5 1.732 2.5z" />
                </svg>
              </div>
              <h3 className="ml-3 text-lg font-semibold text-gray-900">Delete Account</h3>
            </div>
            
            <div className="mb-6">
              <p className="text-gray-600 mb-4">
                Are you sure you want to delete your account? This action cannot be undone and will permanently delete:
              </p>
              <ul className="list-disc list-inside text-sm text-gray-600 space-y-1 ml-4">
                <li>Your profile and account information</li>
                <li>All vehicles and their details</li>
                <li>All fuel entries and history</li>
                <li>All statistics and calculations</li>
                <li>All authentication sessions</li>
              </ul>
              <p className="text-red-600 text-sm mt-4 font-medium">
                Consider exporting your data first if you want to keep a backup.
              </p>
            </div>
            
            <div className="flex justify-end space-x-3">
              <button
                onClick={() => setShowDeleteConfirm(false)}
                className="px-4 py-2 text-gray-700 border border-gray-300 rounded-md hover:bg-gray-50 focus:ring-2 focus:ring-gray-500 focus:ring-offset-2"
              >
                Cancel
              </button>
              <button
                onClick={handleDeleteAccount}
                className="px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700 focus:ring-2 focus:ring-red-500 focus:ring-offset-2"
              >
                Delete Account Permanently
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Settings;