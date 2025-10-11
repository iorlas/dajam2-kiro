/**
 * Authentication context for managing user state across the application.
 */
import { createContext, useContext, useState, useEffect, ReactNode } from 'react';
import { User } from '../types/user';
import { getCurrentUser } from '../api/auth';
import { isAuthError } from '../api/client';

interface AuthContextType {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  login: (user: User) => void;
  logout: () => Promise<void>;
  refreshUser: () => Promise<void>;
  handleAuthError: (error: unknown) => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

interface AuthProviderProps {
  children: ReactNode;
}

export function AuthProvider({ children }: AuthProviderProps) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  const isAuthenticated = user !== null;

  const login = (user: User) => {
    setUser(user);
  };

  const logout = async () => {
    try {
      // Call the API to invalidate the session on the server
      const { signOut } = await import('../api/auth');
      await signOut();
    } catch (error) {
      // Log error but don't prevent local logout
      console.error('Server logout failed:', error);
    } finally {
      // Always clear local user state
      setUser(null);
    }
  };

  const refreshUser = async () => {
    try {
      const currentUser = await getCurrentUser();
      setUser(currentUser);
    } catch (error) {
      if (isAuthError(error)) {
        setUser(null);
      } else {
        // Don't clear user on network errors, etc.
        console.error('Failed to refresh user:', error);
      }
    }
  };

  const handleAuthError = (error: unknown) => {
    if (isAuthError(error)) {
      console.log('Authentication error detected, logging out user');
      setUser(null);
    }
  };

  // Check authentication status on app load
  useEffect(() => {
    const checkAuth = async () => {
      try {
        setIsLoading(true);
        const currentUser = await getCurrentUser();
        setUser(currentUser);
      } catch (error) {
        // User is not authenticated, which is fine
        setUser(null);
      } finally {
        setIsLoading(false);
      }
    };

    checkAuth();
  }, []);

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthenticated,
        isLoading,
        login,
        logout,
        refreshUser,
        handleAuthError,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}

export default AuthContext;