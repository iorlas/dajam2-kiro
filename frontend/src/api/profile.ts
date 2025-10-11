/**
 * Profile API client functions.
 */
import { User, UpdateUserProfileRequest } from '../types/user';
import { apiClient } from './client';

/**
 * Get current user's profile.
 */
export async function getProfile(): Promise<User> {
  return apiClient.get<User>('/profile');
}

/**
 * Update current user's profile.
 */
export async function updateProfile(profileData: UpdateUserProfileRequest): Promise<User> {
  return apiClient.put<User>('/profile', profileData);
}

/**
 * Delete current user's account.
 */
export async function deleteProfile(): Promise<void> {
  return apiClient.delete<void>('/profile');
}

/**
 * Export user's data as CSV.
 */
export async function exportProfileData(): Promise<Blob> {
  const response = await fetch('/api/profile/export', {
    method: 'GET',
    credentials: 'include',
    headers: {
      'Accept': 'text/csv'
    }
  });
  
  if (!response.ok) {
    throw new Error(`Export failed: ${response.statusText}`);
  }
  
  return response.blob();
}