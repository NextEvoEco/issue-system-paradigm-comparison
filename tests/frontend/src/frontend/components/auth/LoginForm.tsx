/**
 * Login Form Component
 *
 * Trace ID: CODE-FE-COMP-LOGIN-001
 * SDS Trace: SDS-DES-FE-002
 * CAS Trace: CAS-AC-004, CAS-DC-001
 */

import { useState, FormEvent } from 'react';
import { useAuthContext } from '../../store/authSlice';
import { Input } from '../common/Input';
import { Button } from '../common/Button';

/**
 * Login form props
 */
export interface LoginFormProps {
  onSuccess?: () => void;
}

/**
 * Login form component
 * Trace: CL-FE-AUTH-001, TEST-E2E-002
 */
export function LoginForm({ onSuccess }: LoginFormProps): React.JSX.Element {
  const { login } = useAuthContext();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [errors, setErrors] = useState<{ username?: string; password?: string }>({});
  const [isLoading, setIsLoading] = useState(false);
  const [submitError, setSubmitError] = useState('');

  const validate = (): boolean => {
    const newErrors: typeof errors = {};

    if (!username) {
      newErrors.username = 'Username is required';
    } else if (username.length < 3) {
      newErrors.username = 'Username must be at least 3 characters';
    }

    if (!password) {
      newErrors.password = 'Password is required';
    } else if (password.length < 8) {
      newErrors.password = 'Password must be at least 8 characters';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e: FormEvent): Promise<void> => {
    e.preventDefault();

    if (!validate()) return;

    setIsLoading(true);
    setSubmitError('');

    try {
      await login(username, password);
      onSuccess?.();
    } catch (error: any) {
      setSubmitError(error.message || 'Login failed. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <h2 className="text-2xl font-bold text-center text-gray-800">Login</h2>

      {submitError && (
        <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded">
          {submitError}
        </div>
      )}

      <Input
        id="login-username"
        label="Username"
        type="text"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
        error={errors.username}
        disabled={isLoading}
        autoComplete="username"
        required
      />

      <Input
        id="login-password"
        label="Password"
        type="password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        error={errors.password}
        disabled={isLoading}
        autoComplete="current-password"
        required
      />

      <Button
        type="submit"
        className="w-full"
        isLoading={isLoading}
        disabled={isLoading}
      >
        Login
      </Button>
    </form>
  );
}
