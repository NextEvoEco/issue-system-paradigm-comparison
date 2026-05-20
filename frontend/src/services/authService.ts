/**
 * Authentication Service
 * Trace IDs: CL-FE-AUTH-001, FN-FE-AUTH-002
 */

import apiClient from './api';
import type { LoginRequest, LoginResponse, RegisterRequest, UserResponse } from '../types';

/**
 * Authentication service for user login, registration, and token management
 * Trace ID: CL-FE-AUTH-001
 * CIS: DC-AUTH-001, DC-AUTH-004
 */
class AuthService {
  /**
   * Login user and store token
   * Trace ID: FN-FE-AUTH-002
   * CIS: DC-AUTH-001, DC-AUTH-003
   */
  async login(username: string, password: string): Promise<LoginResponse> {
    const request: LoginRequest = { username, password };
    const response = await apiClient.post<LoginResponse>('/api/auth/login', request);

    // Store token in API client
    apiClient.setToken(response.token);

    return response;
  }

  /**
   * Register new user
   * Trace ID: FN-FE-AUTH-002
   * CIS: DC-AUTH-001, DC-AUTH-002
   */
  async register(username: string, password: string): Promise<UserResponse> {
    const request: RegisterRequest = { username, password };
    const response = await apiClient.post<UserResponse>('/api/auth/register', request);

    return response;
  }

  /**
   * Logout user and clear token
   * Trace ID: FN-FE-AUTH-002
   * CIS: DC-AUTH-003
   */
  logout(): void {
    apiClient.setToken(null);
  }

  /**
   * Get current authentication token
   * Trace ID: FN-FE-AUTH-001
   */
  getToken(): string | null {
    return apiClient.getToken();
  }

  /**
   * Check if user is authenticated
   * Trace ID: FN-FE-AUTH-002
   */
  isAuthenticated(): boolean {
    return this.getToken() !== null;
  }
}

// Create singleton instance
export const authService = new AuthService();

export default AuthService;
