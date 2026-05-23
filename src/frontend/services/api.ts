/**
 * API Client Configuration
 *
 * Trace ID: CODE-FE-SERVICE-API-001
 * SDS Trace: SDS-INT-FE-001
 * CAS Trace: CAS-IC-003, CAS-IC-004
 */

import axios, { type AxiosInstance, type AxiosError } from 'axios';

/**
 * Get API base URL from environment
 */
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

/**
 * Configured axios instance for API communication
 * Trace: FL-FE-003, CAS-IC-003
 */
export const apiClient: AxiosInstance = axios.create({
  baseURL: `${API_BASE_URL}/api`,
  withCredentials: true,
  headers: {
    'Content-Type': 'application/json'
  }
});

/**
 * Request interceptor to add auth token if stored
 */
apiClient.interceptors.request.use(
  (config) => {
    // Add auth token from localStorage if available
    const token = localStorage.getItem('auth_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

/**
 * Response error interceptor for consistent error handling
 * Trace: CAS-IC-004, DC-ERROR-001, DC-ERROR-003
 */
apiClient.interceptors.response.use(
  (response) => response,
  (error: AxiosError) => {
    // Handle 401 Unauthorized - trigger logout
    if (error.response?.status === 401) {
      // Clear local auth state
      localStorage.removeItem('auth_token');
      localStorage.removeItem('auth_user');

      // Redirect to login if not already there
      if (window.location.pathname !== '/login') {
        window.location.href = '/login';
      }
    }

    // Return standardized error
    return Promise.reject({
      message: error.response?.data?.error?.message || error.message || 'An error occurred',
      status: error.response?.status || 500,
      code: error.response?.data?.error?.code || 'UNKNOWN_ERROR'
    });
  }
);

/**
 * Helper to get error message from API error response
 */
export function getApiErrorMessage(error: any): string {
  if (error.response?.data?.error?.message) {
    return error.response.data.error.message;
  }
  if (error.response?.data?.detail) {
    return error.response.data.detail;
  }
  if (error.message) {
    return error.message;
  }
  return 'An unexpected error occurred';
}

/**
 * Helper to check if error is a validation error
 */
export function isValidationError(error: any): boolean {
  return error.status === 400 || error.code === 'ValidationException';
}

export default apiClient;
