/**
 * Authentication API client functions.
 */
import { User, CreateUserRequest, SignInRequest, AuthResponse } from '../types/user';
import { apiClient } from './client';

/**
 * Sign up a new user.
 */
export async function signUp(userData: CreateUserRequest): Promise<AuthResponse> {
  return apiClient.post<AuthResponse>('/auth/signup', userData);
}

/**
 * Sign in a user.
 */
export async function signIn(credentials: SignInRequest): Promise<AuthResponse> {
  return apiClient.post<AuthResponse>('/auth/signin', credentials);
}

/**
 * Sign out the current user.
 */
export async function signOut(): Promise<void> {
  return apiClient.post<void>('/auth/signout');
}

/**
 * Get current user information.
 */
export async function getCurrentUser(): Promise<User> {
  return apiClient.get<User>('/auth/me');
}