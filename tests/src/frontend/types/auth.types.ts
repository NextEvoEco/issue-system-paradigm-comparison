/**
 * Authentication Types
 *
 * Trace ID: CODE-FE-TYPES-AUTH-001
 * SDS Trace: SDS-INT-FE-001
 * CAS Trace: CAS-INT-003
 */

/**
 * User entity type
 * Trace: DATA-USER-001
 */
export interface User {
  id: number;
  username: string;
  created_at: string;
}

/**
 * Login request payload
 */
export interface LoginRequest {
  username: string;
  password: string;
}

/**
 * Registration request payload
 */
export interface RegisterRequest {
  username: string;
  password: string;
}

/**
 * Authentication response from API
 */
export interface AuthResponse {
  token: string;
  user: User;
}

/**
 * Authentication state
 * Trace: DC-STATE-002
 */
export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
}

/**
 * Authentication action types
 */
export type AuthAction =
  | { type: 'AUTH_LOGIN_SUCCESS'; payload: { user: User; token: string } }
  | { type: 'AUTH_LOGOUT' }
  | { type: 'AUTH_SET_USER'; payload: User }
  | { type: 'AUTH_SET_LOADING'; payload: boolean }
  | { type: 'AUTH_SET_ERROR'; payload: string | null };
