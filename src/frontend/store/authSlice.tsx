/**
 * Authentication State Management
 *
 * Trace ID: CODE-FE-STATE-AUTH-001
 * SDS Trace: SDS-DES-FE-003
 * CAS Trace: CAS-AC-004, CAS-DC-005
 * CIS Trace: DC-STATE-002
 */

import { createContext, useContext, useReducer, useCallback, useEffect, ReactNode } from 'react';
import type { User, AuthState, AuthAction } from '../types/auth.types';
import * as authService from '../services/auth.service';

/**
 * Authentication reducer
 * Trace: FN-FE-STATE-001, DC-STATE-002
 */
export function authReducer(state: AuthState, action: AuthAction): AuthState {
  switch (action.type) {
    case 'AUTH_LOGIN_SUCCESS':
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        isAuthenticated: true,
        isLoading: false,
        error: null
      };

    case 'AUTH_LOGOUT':
      return {
        ...state,
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
        error: null
      };

    case 'AUTH_SET_USER':
      return {
        ...state,
        user: action.payload,
        isAuthenticated: !!action.payload,
        isLoading: false,
        error: null
      };

    case 'AUTH_SET_LOADING':
      return {
        ...state,
        isLoading: true,
        error: null
      };

    case 'AUTH_SET_ERROR':
      return {
        ...state,
        isLoading: false,
        error: 'An error occurred'
      };

    default:
      return state;
  }
}

/**
 * Initial auth state
 */
const initialAuthState: AuthState = {
  user: authService.getAuthUser(),
  token: authService.getAuthToken(),
  isAuthenticated: !!authService.getAuthToken(),
  isLoading: false,
  error: null
};

/**
 * Auth context value interface
 */
export interface AuthContextValue {
  state: AuthState;
  login: (username: string, password: string) => Promise<void>;
  logout: () => Promise<void>;
  register: (username: string, password: string) => Promise<void>;
  checkAuth: () => Promise<void>;
}

/**
 * Auth context
 */
export const AuthContext = createContext<AuthContextValue | null>(null);

/**
 * Auth Provider props
 */
interface AuthProviderProps {
  children: ReactNode;
}

/**
 * Auth Provider component
 * Trace: FL-FE-007
 */
export function AuthProvider({ children }: AuthProviderProps): React.JSX.Element {
  const [state, dispatch] = useReducer(authReducer, initialAuthState);

  /**
   * Check authentication on mount to restore session
   */
  useEffect(() => {
    const token = authService.getAuthToken();
    if (token) {
      checkAuth();
    }
  }, []); // Empty dependency array - run only on mount

  /**
   * Login action
   */
  const login = useCallback(async (username: string, password: string): Promise<void> => {
    try {
      const response = await authService.login({ username, password });
      authService.saveAuthToken(response.token);
      authService.saveAuthUser(response.user);
      dispatch({
        type: 'AUTH_LOGIN_SUCCESS',
        payload: { user: response.user, token: response.token }
      });
    } catch (error: any) {
      // Re-throw error to be handled by UI components
      throw error;
    }
  }, []);

  /**
   * Logout action
   */
  const logout = useCallback(async (): Promise<void> => {
    try {
      await authService.logout();
    } finally {
      authService.clearAuthToken();
      dispatch({ type: 'AUTH_LOGOUT' });
    }
  }, []);

  /**
   * Register action
   */
  const register = useCallback(async (username: string, password: string): Promise<void> => {
    const response = await authService.register({ username, password });
    authService.saveAuthToken(response.token);
    authService.saveAuthUser(response.user);
    dispatch({
      type: 'AUTH_LOGIN_SUCCESS',
      payload: { user: response.user, token: response.token }
    });
  }, []);

  /**
   * Check authentication on mount
   */
  const checkAuth = useCallback(async (): Promise<void> => {
    const token = authService.getAuthToken();
    if (token) {
      try {
        const user = await authService.getCurrentUser();
        authService.saveAuthUser(user);
        dispatch({
          type: 'AUTH_SET_USER',
          payload: user
        });
      } catch {
        // Token invalid, clear it
        authService.clearAuthToken();
        dispatch({ type: 'AUTH_LOGOUT' });
      }
    }
  }, []);

  const value: AuthContextValue = {
    state,
    login,
    logout,
    register,
    checkAuth
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

/**
 * Hook to use auth context
 */
export function useAuthContext(): AuthContextValue {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuthContext must be used within AuthProvider');
  }
  return context;
}
