/**
 * User-related TypeScript interfaces and types.
 */

export interface User {
  id: number;
  email: string;
  displayName?: string;
  preferredCurrency: string;
  preferredDistanceUnit: 'km' | 'mi';
  preferredVolumeUnit: 'L' | 'gal';
  timezone?: string;
  createdAt: string;
  updatedAt: string;
}

export interface CreateUserRequest {
  email: string;
  password: string;
  displayName?: string;
}

export interface UpdateUserProfileRequest {
  displayName?: string;
  preferredCurrency?: string;
  preferredDistanceUnit?: 'km' | 'mi';
  preferredVolumeUnit?: 'L' | 'gal';
  timezone?: string;
}

export interface SignInRequest {
  email: string;
  password: string;
}

export interface AuthResponse {
  user: User;
  message: string;
}