/**
 * Register Page
 *
 * Trace ID: CODE-FE-VIEW-REGISTER-001
 * SDS Trace: SDS-DES-FE-002, SDS-DES-FE-004
 * CAS Trace: CAS-AC-004, CAS-DC-001
 */

import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuthContext } from '../store/authSlice';
import { RegisterForm } from '../components/auth/RegisterForm';

/**
 * Register page component
 * Trace: FL-FE-REGISTER-PAGE-001, TEST-E2E-001
 */
export function RegisterPage(): React.JSX.Element {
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
          <p className="mt-2 text-center text-gray-600">Create your account</p>
        </div>

        <div className="bg-white shadow-md rounded-lg p-8">
          <RegisterForm onSuccess={handleSuccess} />
        </div>

        <p className="text-center text-sm text-gray-600">
          Already have an account?{' '}
          <a href="/login" className="text-blue-600 hover:underline">
            Sign in here
          </a>
        </p>
      </div>
    </div>
  );
}
