/**
 * API Configuration Types
 * Trace IDs: CAS-INT-001, CAS-IC-001
 */

export interface ApiConfig {
  baseURL: string;
  timeout: number;
  headers: Record<string, string>;
}

export const DEFAULT_API_CONFIG: ApiConfig = {
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
};

export interface RequestConfig {
  method: string;
  headers: Record<string, string>;
  body?: string;
}

export interface ErrorResponse {
  error: string;
  details?: unknown;
}
