/**
 * Authentication Context
 * Trace IDs: CL-FE-AUTH-001, CAS-DC-002
 */

import React, { createContext, useContext, useState, useCallback, useEffect } from 'react';
import { authService } from '../services';
import type { AuthContextType, User } from '../types';

const AuthContext = createContext<AuthContextType | undefined>(undefined);

/**
 * Authentication Context Provider
 * Trace ID: CL-FE-AUTH-001
 * CIS: DC-AUTH-004, DC-UI-001
 */
export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  /**
   * Initialize auth state from stored token
   * Trace ID: FN-FE-AUTH-001
   */
  useEffect(() => {
    const storedToken = authService.getToken();
    if (storedToken) {
      setToken(storedToken);
      // Note: We don't have a /me endpoint, so we'll need to
      // fetch user data from login response or store it in localStorage
      const storedUser = localStorage.getItem('auth_user');
      if (storedUser) {
        setUser(JSON.parse(storedUser));
      }
    }
    setLoading(false);
  }, []);

  /**
   * Login user
   * Trace ID: FN-FE-AUTH-002
   * CIS: DC-AUTH-001, DC-AUTH-003
   */
  const login = useCallback(async (username: string, password: string) => {
    const response = await authService.login(username, password);
    setToken(response.token);
    setUser(response.user);
    localStorage.setItem('auth_user', JSON.stringify(response.user));
  }, []);

  /**
   * Register new user
   * Trace ID: FN-FE-AUTH-002
   * CIS: DC-AUTH-001, DC-AUTH-002
   */
  const register = useCallback(async (username: string, password: string) => {
    await authService.register(username, password);
    // Auto-login after registration
    await login(username, password);
  }, [login]);

  /**
   * Logout user
   * Trace ID: FN-FE-AUTH-002
   * CIS: DC-AUTH-003
   */
  const logout = useCallback(() => {
    authService.logout();
    setToken(null);
    setUser(null);
    localStorage.removeItem('auth_user');
  }, []);

  const value: AuthContextType = {
    user,
    token,
    isAuthenticated: !!token,
    login,
    register,
    logout,
    loading,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

/**
 * Use auth context hook
 * Trace ID: FN-FE-AUTH-002
 */
export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};
