/**
 * API Client Service
 * Trace IDs: FN-FE-ISSUE-001, CAS-INT-001, CAS-IC-001
 */

import { DEFAULT_API_CONFIG, type ApiConfig, type RequestConfig } from '../types/api';
import type { ErrorResponse } from '../types/api';

class ApiClient {
  private config: ApiConfig;
  private token: string | null = null;

  constructor(config: ApiConfig = DEFAULT_API_CONFIG) {
    this.config = config;
    this.token = localStorage.getItem('auth_token');
  }

  /**
   * Set authentication token
   * Trace ID: FN-FE-AUTH-001
   */
  setToken(token: string | null): void {
    this.token = token;
    if (token) {
      localStorage.setItem('auth_token', token);
    } else {
      localStorage.removeItem('auth_token');
    }
  }

  /**
   * Get current token
   * Trace ID: FN-FE-AUTH-001
   */
  getToken(): string | null {
    return this.token;
  }

  /**
   * Build request config with auth headers
   * Trace ID: CAS-INT-001
   */
  private buildRequestConfig(method: string, body?: unknown): RequestConfig {
    const headers: Record<string, string> = {
      ...this.config.headers,
    };

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    const config: RequestConfig = {
      method,
      headers,
    };

    if (body) {
      config.body = JSON.stringify(body);
    }

    return config;
  }

  /**
   * Make API request
   * Trace ID: CAS-INT-001
   * CIS: DC-API-001, DC-API-002
   */
  async request<T>(
    endpoint: string,
    method: string = 'GET',
    body?: unknown
  ): Promise<T> {
    const url = `${this.config.baseURL}${endpoint}`;
    const config = this.buildRequestConfig(method, body);

    try {
      const response = await fetch(url, config);

      // Handle 204 No Content
      if (response.status === 204) {
        return undefined as T;
      }

      const data = await response.json();

      if (!response.ok) {
        const errorData = data as ErrorResponse;
        throw new Error(errorData.error || `HTTP ${response.status}`);
      }

      return data as T;
    } catch (error) {
      if (error instanceof Error) {
        throw error;
      }
      throw new Error('An unexpected error occurred');
    }
  }

  /**
   * GET request
   * Trace ID: FN-FE-ISSUE-001
   */
  async get<T>(endpoint: string): Promise<T> {
    return this.request<T>(endpoint, 'GET');
  }

  /**
   * POST request
   * Trace ID: FN-FE-ISSUE-002
   */
  async post<T>(endpoint: string, body: unknown): Promise<T> {
    return this.request<T>(endpoint, 'POST', body);
  }

  /**
   * PUT request
   * Trace ID: FN-FE-ISSUE-002
   */
  async put<T>(endpoint: string, body: unknown): Promise<T> {
    return this.request<T>(endpoint, 'PUT', body);
  }

  /**
   * DELETE request
   * Trace ID: FN-FE-ISSUE-002
   */
  async delete<T>(endpoint: string): Promise<T> {
    return this.request<T>(endpoint, 'DELETE');
  }
}

// Create singleton instance
export const apiClient = new ApiClient();

export default ApiClient;
