/**
 * Protected route component that requires authentication.
 */
import { ReactNode } from 'react';
import { Navigate, useLocation } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import AuthForm from './AuthForm';

interface ProtectedRouteProps {
  children: ReactNode;
  fallback?: ReactNode;
}

export function ProtectedRoute({ children, fallback }: ProtectedRouteProps) {
  const { isAuthenticated, isLoading, login } = useAuth();
  const location = useLocation();

  if (isLoading) {
    return (
      <div className="flex justify-center items-center min-h-64">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
        <span className="ml-2 text-gray-600">Loading...</span>
      </div>
    );
  }

  if (!isAuthenticated) {
    // If we're on a protected route and not authenticated, redirect to home
    if (location.pathname !== '/') {
      return <Navigate to="/" replace />;
    }

    // If we have a custom fallback, use it
    if (fallback) {
      return <>{fallback}</>;
    }

    // Default fallback for inline authentication
    return (
      <div className="max-w-md mx-auto mt-8">
        <div className="bg-white shadow-lg rounded-lg p-6">
          <h2 className="text-2xl font-bold text-center text-gray-900 mb-6">
            Sign In Required
          </h2>
          <p className="text-center text-gray-600 mb-6">
            Please sign in to access this page.
          </p>
          <AuthForm onAuthSuccess={login} />
        </div>
      </div>
    );
  }

  return <>{children}</>;
}

export default ProtectedRoute;