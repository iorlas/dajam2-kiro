/**
 * Hook for handling authentication errors consistently across the app.
 */
import { useCallback } from 'react';
import { useAuth } from '../contexts/AuthContext';
import { isAuthError } from '../api/client';

export function useAuthErrorHandler() {
  const { handleAuthError } = useAuth();

  const handleError = useCallback((error: unknown) => {
    if (isAuthError(error)) {
      handleAuthError(error);
      return true; // Indicates the error was handled
    }
    return false; // Indicates the error was not handled
  }, [handleAuthError]);

  return handleError;
}

export default useAuthErrorHandler;