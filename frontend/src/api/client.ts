/**
 * API client with error handling and interceptors.
 */
import { API_BASE_URL } from './config';

export interface ApiError {
  code: string;
  message: string;
  details?: Record<string, any>;
  correlationId: string;
}

export interface ApiErrorResponse {
  error: ApiError;
}

export class ApiClientError extends Error {
  public readonly apiError: ApiError;
  public readonly status: number;

  constructor(apiError: ApiError, status: number) {
    super(apiError.message);
    this.name = 'ApiClientError';
    this.apiError = apiError;
    this.status = status;
  }
}

export class NetworkError extends Error {
  constructor(message: string = 'Network request failed') {
    super(message);
    this.name = 'NetworkError';
  }
}

/**
 * Enhanced fetch wrapper with error handling and interceptors.
 */
export class ApiClient {
  private baseUrl: string;
  private defaultHeaders: Record<string, string>;

  constructor(baseUrl: string = API_BASE_URL) {
    this.baseUrl = baseUrl;
    this.defaultHeaders = {
      'Content-Type': 'application/json',
    };
  }

  /**
   * Make an API request with error handling.
   */
  async request<T = any>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${this.baseUrl}${endpoint}`;
    
    const config: RequestInit = {
      credentials: 'include',
      headers: {
        ...this.defaultHeaders,
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);
      
      // Handle successful responses
      if (response.ok) {
        // Handle empty responses (like 204 No Content)
        if (response.status === 204 || response.headers.get('content-length') === '0') {
          return {} as T;
        }
        
        const contentType = response.headers.get('content-type');
        if (contentType && contentType.includes('application/json')) {
          return await response.json();
        }
        
        return await response.text() as unknown as T;
      }

      // Handle error responses
      await this.handleErrorResponse(response);
      
    } catch (error) {
      // Handle network errors
      if (error instanceof TypeError && error.message.includes('fetch')) {
        throw new NetworkError('Unable to connect to the server. Please check your connection.');
      }
      
      // Re-throw API errors
      if (error instanceof ApiClientError) {
        throw error;
      }
      
      // Handle unexpected errors
      console.error('Unexpected API error:', error);
      throw new NetworkError('An unexpected error occurred');
    }

    // This should never be reached, but TypeScript requires it
    throw new NetworkError('Request failed');
  }

  /**
   * Handle error responses from the API.
   */
  private async handleErrorResponse(response: Response): Promise<never> {
    let errorData: ApiErrorResponse;
    
    try {
      errorData = await response.json();
    } catch {
      // If we can't parse the error response, create a generic error
      throw new ApiClientError(
        {
          code: 'UNKNOWN_ERROR',
          message: `Request failed with status ${response.status}`,
          correlationId: 'unknown'
        },
        response.status
      );
    }

    // Validate error response structure
    if (!errorData.error || !errorData.error.code || !errorData.error.message) {
      throw new ApiClientError(
        {
          code: 'INVALID_ERROR_RESPONSE',
          message: 'Invalid error response from server',
          correlationId: 'unknown'
        },
        response.status
      );
    }

    throw new ApiClientError(errorData.error, response.status);
  }

  /**
   * GET request
   */
  async get<T = any>(endpoint: string, options: RequestInit = {}): Promise<T> {
    return this.request<T>(endpoint, { ...options, method: 'GET' });
  }

  /**
   * POST request
   */
  async post<T = any>(
    endpoint: string, 
    data?: any, 
    options: RequestInit = {}
  ): Promise<T> {
    const config: RequestInit = {
      ...options,
      method: 'POST',
    };

    if (data !== undefined) {
      config.body = JSON.stringify(data);
    }

    return this.request<T>(endpoint, config);
  }

  /**
   * PUT request
   */
  async put<T = any>(
    endpoint: string, 
    data?: any, 
    options: RequestInit = {}
  ): Promise<T> {
    const config: RequestInit = {
      ...options,
      method: 'PUT',
    };

    if (data !== undefined) {
      config.body = JSON.stringify(data);
    }

    return this.request<T>(endpoint, config);
  }

  /**
   * DELETE request
   */
  async delete<T = any>(endpoint: string, options: RequestInit = {}): Promise<T> {
    return this.request<T>(endpoint, { ...options, method: 'DELETE' });
  }
}

// Create a default API client instance
export const apiClient = new ApiClient();

/**
 * Helper function to get user-friendly error messages.
 */
export function getErrorMessage(error: unknown): string {
  if (error instanceof ApiClientError) {
    return error.apiError.message;
  }
  
  if (error instanceof NetworkError) {
    return error.message;
  }
  
  if (error instanceof Error) {
    return error.message;
  }
  
  return 'An unexpected error occurred';
}

/**
 * Helper function to check if an error is a specific API error code.
 */
export function isApiError(error: unknown, code: string): boolean {
  return error instanceof ApiClientError && error.apiError.code === code;
}

/**
 * Helper function to check if an error is an authentication error.
 */
export function isAuthError(error: unknown): boolean {
  return error instanceof ApiClientError && 
         (error.apiError.code === 'AUTHENTICATION_ERROR' || error.status === 401);
}

/**
 * Helper function to check if an error is a validation error.
 */
export function isValidationError(error: unknown): boolean {
  return error instanceof ApiClientError && error.apiError.code === 'VALIDATION_ERROR';
}