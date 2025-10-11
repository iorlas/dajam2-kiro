/**
 * Profile API client functions.
 */
import { User, UpdateUserProfileRequest } from '../types/user';

const API_BASE_URL = 'http://localhost:8000/api';

/**
 * Get current user's profile.
 */
export async function getProfile(): Promise<User> {
  const response = await fetch(`${API_BASE_URL}/profile`, {
    method: 'GET',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to fetch profile');
  }

  return response.json();
}

/**
 * Update current user's profile.
 */
export async function updateProfile(profileData: UpdateUserProfileRequest): Promise<User> {
  const response = await fetch(`${API_BASE_URL}/profile`, {
    method: 'PUT',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(profileData),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to update profile');
  }

  return response.json();
}

/**
 * Delete current user's account.
 */
export async function deleteProfile(): Promise<void> {
  const response = await fetch(`${API_BASE_URL}/profile`, {
    method: 'DELETE',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to delete account');
  }
}

/**
 * Export user's data.
 */
export async function exportProfileData(): Promise<any> {
  const response = await fetch(`${API_BASE_URL}/profile/export`, {
    method: 'GET',
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
    },
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to export data');
  }

  return response.json();
}