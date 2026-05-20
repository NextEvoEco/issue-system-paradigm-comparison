/**
 * Login Page
 *
 * Trace ID: CODE-FE-VIEW-LOGIN-001
 * SDS Trace: SDS-DES-FE-002, SDS-DES-FE-004
 * CAS Trace: CAS-AC-004, CAS-DC-001
 */

import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuthContext } from '../store/authSlice';
import { LoginForm } from '../components/auth/LoginForm';

/**
 * Login page component
 * Trace: FL-FE-LOGIN-PAGE-001, TEST-E2E-002
 */
export function LoginPage(): React.JSX.Element {
  const { state } = useAuthContext();
  const navigate = useNavigate();

  useEffect(() => {
    if (state.isAuthenticated) {
      navigate('/issues', { replace: true });
    }
  }, [state.isAuthenticated, navigate]);

  const handleSuccess = (): void => {
    navigate('/issues');
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full space-y-8">
        <div>
          <h1 className="text-3xl font-bold text-center text-gray-900">Issue Management System</h1>
          <p className="mt-2 text-center text-gray-600">Sign in to your account</p>
        </div>

        <div className="bg-white shadow-md rounded-lg p-8">
          <LoginForm onSuccess={handleSuccess} />
        </div>

        <p className="text-center text-sm text-gray-600">
          Don't have an account?{' '}
          <a href="/register" className="text-blue-600 hover:underline">
            Register here
          </a>
        </p>
      </div>
    </div>
  );
}
