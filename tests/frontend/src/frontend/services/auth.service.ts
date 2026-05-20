/**
 * Authentication Service
 *
 * Trace ID: CODE-FE-SERVICE-AUTH-001
 * SDS Trace: SDS-INT-FE-001
 * CAS Trace: CAS-INT-004
 */

import apiClient from './api';
import type { User, LoginRequest, RegisterRequest, AuthResponse } from '../types/auth.types';

/**
 * Register a new user
 * Trace: TEST-FE-INT-001, API-AUTH-001
 */
export async function register(data: RegisterRequest): Promise<AuthResponse> {
  const response = await apiClient.post<AuthResponse>('/auth/register', data);
  return response.data;
}

/**
 * Login with username and password
 * Trace: TEST-FE-INT-002, API-AUTH-001
 */
export async function login(data: LoginRequest): Promise<AuthResponse> {
  const response = await apiClient.post<AuthResponse>('/auth/login', data);
  return response.data;
}

/**
 * Logout current user
 * Trace: API-AUTH-001
 */
export async function logout(): Promise<void> {
  await apiClient.post('/auth/logout');
}

/**
 * Get current authenticated user
 * Trace: API-AUTH-001
 */
export async function getCurrentUser(): Promise<User> {
  const response = await apiClient.get<User>('/auth/me');
  return response.data;
}

/**
 * Save auth token to localStorage
 */
export function saveAuthToken(token: string): void {
  localStorage.setItem('auth_token', token);
}

/**
 * Get auth token from localStorage
 */
export function getAuthToken(): string | null {
  return localStorage.getItem('auth_token');
}

/**
 * Clear auth token from localStorage
 */
export function clearAuthToken(): void {
  localStorage.removeItem('auth_token');
  localStorage.removeItem('auth_user');
}

/**
 * Save user to localStorage
 */
export function saveAuthUser(user: User): void {
  localStorage.setItem('auth_user', JSON.stringify(user));
}

/**
 * Get user from localStorage
 */
export function getAuthUser(): User | null {
  const userStr = localStorage.getItem('auth_user');
  if (userStr) {
    try {
      return JSON.parse(userStr) as User;
    } catch {
      return null;
    }
  }
  return null;
}
