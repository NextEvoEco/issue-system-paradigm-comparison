/**
 * Protected Route Component
 * Trace IDs: CAS-SEC-001, CAS-DC-002
 */

import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../hooks';

/**
 * Protected route component that requires authentication
 * Trace ID: CAS-SEC-001
 * CIS: DC-AUTH-004, DC-UI-001
 */
export const ProtectedRoute: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { isAuthenticated, loading } = useAuth();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return <>{children}</>;
};
