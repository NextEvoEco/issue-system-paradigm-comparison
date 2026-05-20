/**
 * Frontend Test Setup
 *
 * Configures the test environment for Vitest frontend tests.
 */

import { vi } from 'vitest';

// Import all mock modules
import { mockApiClient, resetMocks } from './mocks/api';
import { mockRouter, resetRouterMocks } from './mocks/router';
import { mockAuthStore, mockIssueStore, resetStateMocks } from './mocks/state';
import { mockApp, resetAppMocks } from './mocks/app';

// Global setup before all tests
beforeAll(() => {
  // Setup global test environment
  global.console = {
    ...console,
    // Suppress expected warnings during tests
    warn: vi.fn(),
    error: vi.fn()
  };
});

// Reset before each test
beforeEach(() => {
  resetMocks();
  resetRouterMocks();
  resetStateMocks();
  resetAppMocks();
});

// Export mocks for use in tests
export {
  mockApiClient,
  mockRouter,
  mockAuthStore,
  mockIssueStore,
  mockApp
};

// Export types
export type { User, Session, Issue, Comment, AuthResponse, IssueListResponse } from './mocks/api';
export type { Route } from './mocks/router';
export type { AuthState, IssueState } from './mocks/state';

// Helper functions for tests
export const createMockUser = (overrides: Partial<User> = {}): User => ({
  id: 1,
  username: 'testuser',
  created_at: '2024-01-01T00:00:00Z',
  ...overrides
});

export const createMockIssue = (overrides: Partial<Issue> = {}): Issue => ({
  id: 1,
  title: 'Test Issue',
  description: 'Test description',
  status: 'Open',
  priority: 'Medium',
  assignee_id: null,
  reporter_id: 1,
  created_at: '2024-01-01T00:00:00Z',
  updated_at: '2024-01-01T00:00:00Z',
  ...overrides
});

export const createMockComment = (overrides: Partial<Comment> = {}): Comment => ({
  id: 1,
  issue_id: 1,
  user_id: 1,
  content: 'Test comment',
  created_at: '2024-01-01T00:00:00Z',
  ...overrides
});

export const waitFor = (ms: number): Promise<void> =>
  new Promise(resolve => setTimeout(resolve, ms));

export const mockAuthenticatedState = (): void => {
  const user = createMockUser();
  const token = 'mock-token-123';
  mockAuthStore.login(user, token);
};

export const mockUnauthenticatedState = (): void => {
  mockAuthStore.logout();
};

export default {};
