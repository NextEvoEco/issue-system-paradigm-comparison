/**
 * Vitest Configuration and Setup for Frontend Tests
 */

import { vi } from 'vitest';

// Mock DOM environment
global.Element = class Element {
  classList = {
    add: vi.fn(),
    remove: vi.fn(),
    contains: vi.fn(() => false)
  };
  addEventListener = vi.fn();
  removeEventListener = vi.fn();
  dispatchEvent = vi.fn();
  querySelector = vi.fn(() => null);
  querySelectorAll = vi.fn(() => []);
};

global.document = {
  createElement: vi.fn(() => ({
    addEventListener: vi.fn(),
    removeEventListener: vi.fn(),
    classList: {
      add: vi.fn(),
      remove: vi.fn(),
      contains: vi.fn(() => false)
    },
    style: {},
    querySelector: vi.fn(() => null),
    querySelectorAll: vi.fn(() => [])
  })),
  getElementById: vi.fn(() => null),
  querySelector: vi.fn(() => null),
  querySelectorAll: vi.fn(() => []),
  body: {
    appendChild: vi.fn(),
    removeChild: vi.fn()
  }
} as any;

global.window = {
  location: {
    href: '',
    pathname: '/',
    search: '',
    hash: '',
    reload: vi.fn(),
    assign: vi.fn(),
    replace: vi.fn()
  },
  history: {
    pushState: vi.fn(),
    replaceState: vi.fn(),
    back: vi.fn(),
    forward: vi.fn(),
    go: vi.fn()
  },
  localStorage: {
    getItem: vi.fn(() => null),
    setItem: vi.fn(),
    removeItem: vi.fn(),
    clear: vi.fn()
  },
  sessionStorage: {
    getItem: vi.fn(() => null),
    setItem: vi.fn(),
    removeItem: vi.fn(),
    clear: vi.fn()
  },
  addEventListener: vi.fn(),
  removeEventListener: vi.fn(),
  dispatchEvent: vi.fn()
} as any;

global.navigator = {
  userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
  language: 'en-US',
  platform: 'Win32'
} as any;

// Mock fetch globally
global.fetch = vi.fn(() =>
  Promise.resolve({
    ok: true,
    status: 200,
    json: async () => ({}),
    text: async () => '',
    blob: async () => new Blob(),
    arrayBuffer: async () => new ArrayBuffer(0),
    headers: new Map()
  })
);

// Mock setTimeout/setInterval
global.setTimeout = vi.fn((fn, delay) => {
  return (fn as any)() as unknown as NodeJS.Timeout;
}) as any;

global.setInterval = vi.fn(() => {} as any);

global.clearTimeout = vi.fn();
global.clearInterval = vi.fn();

// Mock console methods to reduce noise in tests
global.console = {
  log: vi.fn(),
  error: vi.fn(),
  warn: vi.fn(),
  info: vi.fn(),
  debug: vi.fn()
};

// Import and setup mock utilities
import { resetMockAPI } from './mocks/api';
import { resetMockRouter } from './mocks/router';
import { resetMockState } from './mocks/state';
import { resetMockApp as resetAppMocks } from './mocks/app';

// Global setup function
export function setupTestEnvironment(): void {
  // Reset all mocks before each test
  resetMockAPI();
  resetMockRouter();
  resetMockState();
  resetAppMocks();
}

// Global teardown function
export function teardownTestEnvironment(): void {
  // Cleanup after each test
}

// Helper function to create test context
export function createTestContext() {
  setupTestEnvironment();

  return {
    teardown: () => teardownTestEnvironment()
  };
}

// Mock performance API
global.performance = {
  now: vi.fn(() => Date.now())
} as any;

// Mock requestIdleCallback
global.requestIdleCallback = vi.fn((cb) => {
  setTimeout(() => cb({ didTimeout: false, timeRemaining: () => 0 }), 0);
  return 1;
});

global.cancelIdleCallback = vi.fn();

// Export test helpers
export { resetMockAPI, resetMockRouter, resetMockState, resetAppMocks };