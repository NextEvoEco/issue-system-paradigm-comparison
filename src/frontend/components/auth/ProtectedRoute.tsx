/**
 * Protected Route Component
 *
 * Route guard component that enforces authentication and authorization requirements.
 * Checks authentication status, verifies user permissions for protected resources,
 * handles account status validation, and redirects unauthorized users appropriately.
 *
 * Trace IDs:
 * - CL-FE-AUTHZ-001, FL-FE-011
 * - FR-AUTH-003, FR-USER-004, FR-USER-006, NFR-SEC-003
 * - SDS-DES-APP-006, SDS-ERR-AUTH-001
 * - CAS-DC-006, CAS-TC-007
 * - DC-AUTH-003, DC-USER-004
 */

import React from 'react';
import { Navigate, useLocation } from 'react-router-dom';

interface ProtectedRouteProps {
  children: React.ReactNode;
  requireAdmin?: boolean;
  resource?: string;
  resourceId?: number;
  action?: string;
}

/**
 * Protected Route Component
 *
 * Route guard that enforces authentication and authorization.
 * Redirects unauthorized users to appropriate pages.
 *
 * Trace: CL-FE-AUTHZ-001, FL-FE-011, FR-AUTH-003, FR-USER-004, NFR-SEC-003
 */
const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  requireAdmin = false,
  resource,
  resourceId,
  action
}) => {
  const location = useLocation();

  // Get authentication state from localStorage
  const isAuthenticated = localStorage.getItem('isAuthenticated') === 'true';
  const userJson = localStorage.getItem('user');
  const user = userJson ? JSON.parse(userJson) : null;

  // Check if user is authenticated
  if (!isAuthenticated || !user) {
    // Redirect to login with return URL
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  // Check if user account is active
  if (user.status === 'inactive') {
    // User account is inactive - show account suspended page
    return <Navigate to="/account-suspended" replace />;
  }

  // Check if user is deleted
  if (user.is_deleted) {
    // User account is deleted - redirect to login
    return <Navigate to="/login" replace />;
  }

  // Check admin requirements
  if (requireAdmin && !user.is_admin) {
    // User is not an admin - redirect to access denied
    return <Navigate to="/access-denied" replace />;
  }

  // Additional resource-based authorization checks would go here
  // For now, we rely on backend API enforcement
  // Frontend only checks basic authentication and account status

  return <>{children}</>;
};

export default ProtectedRoute;