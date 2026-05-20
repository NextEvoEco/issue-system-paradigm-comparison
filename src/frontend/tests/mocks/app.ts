/**
 * Mock App Setup for Frontend Tests
 *
 * This file provides mock app-level setup and configurations.
 */

import { vi } from 'vitest';

// Mock environment configuration
export const mockEnv = {
  VITE_API_URL: 'http://localhost:8000',
  VITE_APP_NAME: 'Issue Management System',
  VITE_APP_VERSION: '1.0.0',
  NODE_ENV: 'test'
};

// Mock app context
export const mockAppContext = {
  isAuthenticated: false,
  currentUser: null,
  theme: 'light',
  language: 'en'
};

// Mock global app methods
export const mockApp = {
  initialize: vi.fn(async (): Promise<void> => {
    // Simulate app initialization
    return Promise.resolve();
  }),

  destroy: vi.fn((): void => {
    // Simulate app cleanup
  }),

  showError: vi.fn((message: string): void => {
    // Mock error display
    console.error('[Mock App Error]', message);
  }),

  showNotification: vi.fn((message: string, type: 'success' | 'info' | 'warning' | 'error' = 'info'): void => {
    // Mock notification display
    console.log(`[Mock App Notification ${type}]`, message);
  }),

  confirm: vi.fn((message: string): Promise<boolean> => {
    // Mock confirmation dialog - always return true in tests
    return Promise.resolve(true);
  })
};

// Mock window location
export const mockLocation = {
  href: '',
  pathname: '/',
  search: '',
  hash: '',

  reload: vi.fn((): void => {
    // Mock location reload
  }),

  assign: vi.fn((url: string): void => {
    mockLocation.href = url;
  })
};

// Mock localStorage
export const mockLocalStorage = {
  store: new Map<string, string>(),

  getItem: vi.fn((key: string): string | null => {
    return mockLocalStorage.store.get(key) || null;
  }),

  setItem: vi.fn((key: string, value: string): void => {
    mockLocalStorage.store.set(key, value);
  }),

  removeItem: vi.fn((key: string): void => {
    mockLocalStorage.store.delete(key);
  }),

  clear: vi.fn((): void => {
    mockLocalStorage.store.clear();
  }),

  get length(): number {
    return mockLocalStorage.store.size;
  },

  key: vi.fn((index: number): string | null => {
    const keys = Array.from(mockLocalStorage.store.keys());
    return keys[index] || null;
  }),

  reset: vi.fn((): void => {
    mockLocalStorage.store.clear();
    mockLocalStorage.getItem.mockClear();
    mockLocalStorage.setItem.mockClear();
    mockLocalStorage.removeItem.mockClear();
    mockLocalStorage.clear.mockClear();
    mockLocalStorage.key.mockClear();
  })
};

// Mock sessionStorage
export const mockSessionStorage = {
  store: new Map<string, string>(),

  getItem: vi.fn((key: string): string | null => {
    return mockSessionStorage.store.get(key) || null;
  }),

  setItem: vi.fn((key: string, value: string): void => {
    mockSessionStorage.store.set(key, value);
  }),

  removeItem: vi.fn((key: string): void => {
    mockSessionStorage.store.delete(key);
  }),

  clear: vi.fn((): void => {
    mockSessionStorage.store.clear();
  }),

  reset: vi.fn((): void => {
    mockSessionStorage.store.clear();
    mockSessionStorage.getItem.mockClear();
    mockSessionStorage.setItem.mockClear();
    mockSessionStorage.removeItem.mockClear();
    mockSessionStorage.clear.mockClear();
  })
};

// Reset function for test isolation
export const resetAppMocks = (): void => {
  mockApp.initialize.mockClear();
  mockApp.destroy.mockClear();
  mockApp.showError.mockClear();
  mockApp.showNotification.mockClear();
  mockApp.confirm.mockClear();
  mockLocation.reload.mockClear();
  mockLocation.assign.mockClear();
  mockLocalStorage.reset();
  mockSessionStorage.reset();
};

export default { mockEnv, mockAppContext, mockApp, mockLocation, mockLocalStorage, mockSessionStorage };
