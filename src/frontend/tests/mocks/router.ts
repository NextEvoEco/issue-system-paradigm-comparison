/**
 * Mock Router for Frontend Tests
 *
 * This file provides mock router implementations to ensure
 * navigation tests can run without requiring actual routing setup.
 */

import { vi } from 'vitest';

// Mock route definitions
export interface Route {
  path: string;
  component: string;
  protected: boolean;
}

export const mockRoutes: Route[] = [
  { path: '/login', component: 'LoginForm', protected: false },
  { path: '/register', component: 'RegisterForm', protected: false },
  { path: '/issues', component: 'IssueList', protected: true },
  { path: '/issues/:id', component: 'IssueDetail', protected: true },
  { path: '/issues/new', component: 'IssueForm', protected: true },
  { path: '/', component: 'Home', protected: false }
];

// Mock navigation state
let currentPath = '/';
let currentParams: Record<string, string> = {};

// Mock router implementation
export const mockRouter = {
  navigate: vi.fn((path: string, params?: Record<string, string>): void => {
    currentPath = path;
    if (params) {
      currentParams = params;
    }
  }),

  push: vi.fn((path: string): void => {
    currentPath = path;
  }),

  replace: vi.fn((path: string): void => {
    currentPath = path;
  }),

  back: vi.fn((): void => {
    currentPath = '/';
  }),

  getCurrentPath: vi.fn((): string => currentPath),

  getCurrentParams: vi.fn((): Record<string, string> => currentParams),

  // Route protection check
  isProtectedRoute: vi.fn((path: string): boolean => {
    const route = mockRoutes.find(r => path.match(r.path.replace(':id', '[^/]+')));
    return route?.protected || false;
  }),

  // Get route component name
  getRouteComponent: vi.fn((path: string): string | null => {
    const route = mockRoutes.find(r => path.match(r.path.replace(':id', '[^/]+')));
    return route?.component || null;
  })
};

// Mock navigation hook for React Router
export const mockNavigate = vi.fn();

// Mock useParams hook
export const mockUseParams = vi.fn((): Record<string, string> => currentParams);

// Mock useLocation hook
export const mockUseLocation = vi.fn(() => ({ pathname: currentPath }));

// Reset function for test isolation
export const resetRouterMocks = (): void => {
  currentPath = '/';
  currentParams = {};
  mockRouter.navigate.mockClear();
  mockRouter.push.mockClear();
  mockRouter.replace.mockClear();
  mockRouter.back.mockClear();
  mockRouter.getCurrentPath.mockClear();
  mockRouter.isProtectedRoute.mockClear();
  mockRouter.getRouteComponent.mockClear();
  mockNavigate.mockClear();
  mockUseParams.mockClear();
  mockUseLocation.mockClear();
};

export default mockRouter;
