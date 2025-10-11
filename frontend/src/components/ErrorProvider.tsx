/**
 * Global error context and provider for handling application errors.
 */
import React, { createContext, useContext, useState, ReactNode } from 'react';
import { ApiClientError, NetworkError, getErrorMessage } from '../api/client';

export interface ErrorInfo {
  id: string;
  message: string;
  type: 'error' | 'warning' | 'info';
  timestamp: Date;
  correlationId?: string;
  dismissible?: boolean;
}

interface ErrorContextType {
  errors: ErrorInfo[];
  addError: (error: unknown, type?: ErrorInfo['type']) => void;
  removeError: (id: string) => void;
  clearErrors: () => void;
}

const ErrorContext = createContext<ErrorContextType | undefined>(undefined);

interface ErrorProviderProps {
  children: ReactNode;
}

export function ErrorProvider({ children }: ErrorProviderProps) {
  const [errors, setErrors] = useState<ErrorInfo[]>([]);

  const addError = (error: unknown, type: ErrorInfo['type'] = 'error') => {
    const errorInfo: ErrorInfo = {
      id: Math.random().toString(36).substr(2, 9),
      message: getErrorMessage(error),
      type,
      timestamp: new Date(),
      dismissible: true,
    };

    // Add correlation ID if available
    if (error instanceof ApiClientError) {
      errorInfo.correlationId = error.apiError.correlationId;
    }

    setErrors(prev => [...prev, errorInfo]);

    // Auto-remove non-error messages after 5 seconds
    if (type !== 'error') {
      setTimeout(() => {
        removeError(errorInfo.id);
      }, 5000);
    }
  };

  const removeError = (id: string) => {
    setErrors(prev => prev.filter(error => error.id !== id));
  };

  const clearErrors = () => {
    setErrors([]);
  };

  return (
    <ErrorContext.Provider value={{ errors, addError, removeError, clearErrors }}>
      {children}
    </ErrorContext.Provider>
  );
}

export function useError() {
  const context = useContext(ErrorContext);
  if (context === undefined) {
    throw new Error('useError must be used within an ErrorProvider');
  }
  return context;
}

/**
 * Error display component
 */
export function ErrorDisplay() {
  const { errors, removeError } = useError();

  if (errors.length === 0) {
    return null;
  }

  return (
    <div className="fixed top-4 right-4 z-50 space-y-2 max-w-md">
      {errors.map((error) => (
        <div
          key={error.id}
          className={`
            p-4 rounded-lg shadow-lg border-l-4 bg-white
            ${error.type === 'error' ? 'border-red-500' : ''}
            ${error.type === 'warning' ? 'border-yellow-500' : ''}
            ${error.type === 'info' ? 'border-blue-500' : ''}
          `}
        >
          <div className="flex items-start">
            <div className="flex-shrink-0">
              {error.type === 'error' && (
                <svg className="h-5 w-5 text-red-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L3.732 16.5c-.77.833.192 2.5 1.732 2.5z" />
                </svg>
              )}
              {error.type === 'warning' && (
                <svg className="h-5 w-5 text-yellow-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L3.732 16.5c-.77.833.192 2.5 1.732 2.5z" />
                </svg>
              )}
              {error.type === 'info' && (
                <svg className="h-5 w-5 text-blue-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              )}
            </div>
            
            <div className="ml-3 flex-1">
              <p className={`
                text-sm font-medium
                ${error.type === 'error' ? 'text-red-800' : ''}
                ${error.type === 'warning' ? 'text-yellow-800' : ''}
                ${error.type === 'info' ? 'text-blue-800' : ''}
              `}>
                {error.message}
              </p>
              
              {error.correlationId && (
                <p className="mt-1 text-xs text-gray-500">
                  ID: {error.correlationId}
                </p>
              )}
            </div>
            
            {error.dismissible && (
              <div className="ml-4 flex-shrink-0">
                <button
                  onClick={() => removeError(error.id)}
                  className="inline-flex text-gray-400 hover:text-gray-600 focus:outline-none focus:text-gray-600"
                >
                  <svg className="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                  </svg>
                </button>
              </div>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}