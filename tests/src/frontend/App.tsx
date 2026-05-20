/**
 * Root Application Component
 *
 * Trace ID: CODE-FE-APP-001
 * SDS Trace: SDS-DES-FE-002, SDS-DES-FE-004
 * CAS Trace: CAS-AC-004, CAS-AC-005
 */

import { Routes, Route, Navigate } from 'react-router-dom';
import { useAuthContext } from './store/authSlice';
import { LoginPage } from './views/LoginPage';
import { RegisterPage } from './views/RegisterPage';
import { IssueListPage } from './views/IssueListPage';
import { IssueDetailPage } from './views/IssueDetailPage';
import { IssueForm } from './components/issues/IssueForm';

/**
 * Protected route wrapper
 * Trace: SDS-DES-FE-004
 */
function ProtectedRoute({ children }: { children: React.JSX.Element }): React.JSX.Element | null {
  const { state } = useAuthContext();

  if (!state.isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  return children;
}

/**
 * Public route wrapper (redirects if authenticated)
 */
function PublicRoute({ children }: { children: React.JSX.Element }): React.JSX.Element | null {
  const { state } = useAuthContext();

  if (state.isAuthenticated) {
    return <Navigate to="/issues" replace />;
  }

  return children;
}

/**
 * Root App component with routing
 * Trace: FL-FE-002, CAS-AC-005, CAS-DC-002
 */
export default function App(): React.JSX.Element {
  return (
    <Routes>
      {/* Public routes */}
      <Route
        path="/login"
        element={
          <PublicRoute>
            <LoginPage />
          </PublicRoute>
        }
      />
      <Route
        path="/register"
        element={
          <PublicRoute>
            <RegisterPage />
          </PublicRoute>
        }
      />

      {/* Protected routes */}
      <Route
        path="/"
        element={
          <ProtectedRoute>
            <Navigate to="/issues" replace />
          </ProtectedRoute>
        }
      />
      <Route
        path="/issues"
        element={
          <ProtectedRoute>
            <IssueListPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/issues/new"
        element={
          <ProtectedRoute>
            <IssueForm mode="create" />
          </ProtectedRoute>
        }
      />
      <Route
        path="/issues/:id"
        element={
          <ProtectedRoute>
            <IssueDetailPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/issues/:id/edit"
        element={
          <ProtectedRoute>
            <IssueForm mode="edit" />
          </ProtectedRoute>
        }
      />

      {/* Catch all route */}
      <Route path="*" element={<Navigate to="/issues" replace />} />
    </Routes>
  );
}
