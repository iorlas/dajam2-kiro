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
 * Export user's data.
 */
export async function exportProfileData(): Promise<any> {
  return apiClient.get<any>('/profile/export');
}