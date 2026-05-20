/**
 * Mock State Management for Frontend Tests
 *
 * This file provides mock state management implementations to ensure
 * state-related tests can run without requiring actual Redux/Context setup.
 */

import { vi } from 'vitest';
import type { User, Issue } from './api';

// Auth state
interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
}

// Issue state
interface IssueState {
  issues: Issue[];
  currentIssue: Issue | null;
  loading: boolean;
  error: string | null;
}

// Initial states
const initialAuthState: AuthState = {
  user: null,
  token: null,
  isAuthenticated: false
};

const initialIssueState: IssueState = {
  issues: [],
  currentIssue: null,
  loading: false,
  error: null
};

// Current state
let authState: AuthState = { ...initialAuthState };
let issueState: IssueState = { ...initialIssueState };

// Mock state subscribers
const authSubscribers: Set<(state: AuthState) => void> = new Set();
const issueSubscribers: Set<(state: IssueState) => void> = new Set();

// Mock auth store
export const mockAuthStore = {
  getState: vi.fn((): AuthState => ({ ...authState })),

  setState: vi.fn((updates: Partial<AuthState>): void => {
    authState = { ...authState, ...updates };

    // Check authentication status based on token presence
    if (authState.token && !authState.user) {
      authState.isAuthenticated = false;
    } else if (authState.token && authState.user) {
      authState.isAuthenticated = true;
    } else {
      authState.isAuthenticated = false;
    }

    // Notify subscribers
    authSubscribers.forEach(subscriber => subscriber({ ...authState }));
  }),

  subscribe: vi.fn((callback: (state: AuthState) => void): (() => void) => {
    authSubscribers.add(callback);
    return () => authSubscribers.delete(callback);
  }),

  // Actions
  login: vi.fn((user: User, token: string): void => {
    mockAuthStore.setState({ user, token, isAuthenticated: true });
  }),

  logout: vi.fn((): void => {
    mockAuthStore.setState({ user: null, token: null, isAuthenticated: false });
  }),

  setUser: vi.fn((user: User): void => {
    mockAuthStore.setState({ user });
  }),

  reset: vi.fn((): void => {
    authState = { ...initialAuthState };
    authSubscribers.clear();
    mockAuthStore.getState.mockClear();
    mockAuthStore.setState.mockClear();
    mockAuthStore.subscribe.mockClear();
    mockAuthStore.login.mockClear();
    mockAuthStore.logout.mockClear();
    mockAuthStore.setUser.mockClear();
  })
};

// Mock issue store
export const mockIssueStore = {
  getState: vi.fn((): IssueState => ({ ...issueState })),

  setState: vi.fn((updates: Partial<IssueState>): void => {
    issueState = { ...issueState, ...updates };
    issueSubscribers.forEach(subscriber => subscriber({ ...issueState }));
  }),

  subscribe: vi.fn((callback: (state: IssueState) => void): (() => void) => {
    issueSubscribers.add(callback);
    return () => issueSubscribers.delete(callback);
  }),

  // Actions
  setIssues: vi.fn((issues: Issue[]): void => {
    mockIssueStore.setState({ issues });
  }),

  setCurrentIssue: vi.fn((issue: Issue | null): void => {
    mockIssueStore.setState({ currentIssue: issue });
  }),

  setLoading: vi.fn((loading: boolean): void => {
    mockIssueStore.setState({ loading });
  }),

  setError: vi.fn((error: string | null): void => {
    mockIssueStore.setState({ error });
  }),

  addIssue: vi.fn((issue: Issue): void => {
    issueState.issues = [...issueState.issues, issue];
    issueSubscribers.forEach(subscriber => subscriber({ ...issueState }));
  }),

  updateIssue: vi.fn((id: number, updates: Partial<Issue>): void => {
    issueState.issues = issueState.issues.map(i =>
      i.id === id ? { ...i, ...updates } : i
    );
    if (issueState.currentIssue?.id === id) {
      issueState.currentIssue = { ...issueState.currentIssue, ...updates };
    }
    issueSubscribers.forEach(subscriber => subscriber({ ...issueState }));
  }),

  removeIssue: vi.fn((id: number): void => {
    issueState.issues = issueState.issues.filter(i => i.id !== id);
    if (issueState.currentIssue?.id === id) {
      issueState.currentIssue = null;
    }
    issueSubscribers.forEach(subscriber => subscriber({ ...issueState }));
  }),

  reset: vi.fn((): void => {
    issueState = { ...initialIssueState };
    issueSubscribers.clear();
    mockIssueStore.getState.mockClear();
    mockIssueStore.setState.mockClear();
    mockIssueStore.subscribe.mockClear();
    mockIssueStore.setIssues.mockClear();
    mockIssueStore.setCurrentIssue.mockClear();
    mockIssueStore.setLoading.mockClear();
    mockIssueStore.setError.mockClear();
    mockIssueStore.addIssue.mockClear();
    mockIssueStore.updateIssue.mockClear();
    mockIssueStore.removeIssue.mockClear();
  })
};

// Reset function for test isolation
export const resetStateMocks = (): void => {
  mockAuthStore.reset();
  mockIssueStore.reset();
};

export default { mockAuthStore, mockIssueStore };
