/**
 * Mock React App Components for Frontend Testing
 * Simulates React app behavior for frontend tests
 */

import { mockState, createMockUser, createMockIssue, createMockComment } from './state';
import { mockRouter, navigateTo } from './router';
import { mockAPIClient } from './api';

export interface MockComponent {
  render: () => string;
  props: Record<string, any>;
  state: Record<string, any>;
}

export interface MockAppContext {
  auth: {
    user: any;
    token: string | null;
    isAuthenticated: boolean;
    login: (username: string, password: string) => Promise<boolean>;
    logout: () => void;
  };
  issues: {
    issues: any[];
    currentIssue: any | null;
    loadIssues: (filters?: any) => Promise<void>;
    loadIssue: (id: number) => Promise<void>;
    createIssue: (data: any) => Promise<void>;
    updateIssue: (id: number, data: any) => Promise<void>;
    deleteIssue: (id: number) => Promise<void>;
  };
  comments: {
    comments: any[];
    loadComments: (issueId: number) => Promise<void>;
    createComment: (issueId: number, content: string) => Promise<void>;
    updateComment: (id: number, content: string) => Promise<void>;
    deleteComment: (id: number) => Promise<void>;
  };
  router: {
    location: any;
    navigate: (path: string) => void;
    params: Record<string, string>;
  };
}

class MockAppManager {
  private componentRegistry: Map<string, MockComponent> = new Map();
  private currentRoute: string = '/';

  registerComponent(name: string, component: MockComponent): void {
    this.componentRegistry.set(name, component);
  }

  getComponent(name: string): MockComponent | undefined {
    return this.componentRegistry.get(name);
  }

  setCurrentRoute(route: string): void {
    this.currentRoute = route;
  }

  getCurrentRoute(): string {
    return this.currentRoute;
  }

  reset(): void {
    this.componentRegistry.clear();
    this.currentRoute = '/';
  }
}

// Mock authentication context
class MockAuthContext {
  async login(username: string, password: string): Promise<boolean> {
    mockState.setAuthLoading(true);
    mockState.setAuthError(null);

    try {
      const response = await mockAPIClient.post('/api/auth/login', {
        username,
        password
      });

      if (response.ok) {
        const { token, user } = response.data;
        mockState.login(user, token);
        mockAPIClient.setToken(token);
        return true;
      } else {
        mockState.setAuthError(response.data.error || 'Login failed');
        return false;
      }
    } catch (error: any) {
      mockState.setAuthError(error.message || 'Login failed');
      return false;
    } finally {
      mockState.setAuthLoading(false);
    }
  }

  async register(username: string, password: string, email?: string): Promise<boolean> {
    mockState.setAuthLoading(true);
    mockState.setAuthError(null);

    try {
      const response = await mockAPIClient.post('/api/auth/register', {
        username,
        password,
        email
      });

      if (response.ok) {
        return true;
      } else {
        mockState.setAuthError(response.data.error || 'Registration failed');
        return false;
      }
    } catch (error: any) {
      mockState.setAuthError(error.message || 'Registration failed');
      return false;
    } finally {
      mockState.setAuthLoading(false);
    }
  }

  logout(): void {
    mockState.logout();
    mockAPIClient.setToken(null);
    navigateTo('/login');
  }

  isAuthenticated(): boolean {
    return mockState.getAuthState().isAuthenticated;
  }

  getCurrentUser(): any {
    return mockState.getAuthState().user;
  }

  getToken(): string | null {
    return mockState.getAuthState().token;
  }
}

// Mock issues context
class MockIssuesContext {
  async loadIssues(filters?: any): Promise<void> {
    mockState.setIssuesLoading(true);
    mockState.setIssuesError(null);

    try {
      const response = await mockAPIClient.get('/api/issues');

      if (response.ok) {
        const { issues } = response.data;
        mockState.setIssues(issues);

        if (filters) {
          mockState.setIssuesFilter(filters);
        }
      } else {
        mockState.setIssuesError(response.data.error || 'Failed to load issues');
      }
    } catch (error: any) {
      mockState.setIssuesError(error.message || 'Failed to load issues');
    } finally {
      mockState.setIssuesLoading(false);
    }
  }

  async loadIssue(id: number): Promise<void> {
    mockState.setIssuesLoading(true);
    mockState.setIssuesError(null);

    try {
      const response = await mockAPIClient.get(`/api/issues/${id}`);

      if (response.ok) {
        const { issue, comments } = response.data;
        mockState.setCurrentIssue(issue);
        mockState.setComments(comments);
      } else {
        mockState.setIssuesError(response.data.error || 'Failed to load issue');
      }
    } catch (error: any) {
      mockState.setIssuesError(error.message || 'Failed to load issue');
    } finally {
      mockState.setIssuesLoading(false);
    }
  }

  async createIssue(data: any): Promise<void> {
    mockState.setIssuesLoading(true);
    mockState.setIssuesError(null);

    try {
      const response = await mockAPIClient.post('/api/issues', data);

      if (response.ok) {
        const issue = response.data;
        mockState.addIssue(issue);
      } else {
        mockState.setIssuesError(response.data.error || 'Failed to create issue');
      }
    } catch (error: any) {
      mockState.setIssuesError(error.message || 'Failed to create issue');
    } finally {
      mockState.setIssuesLoading(false);
    }
  }

  async updateIssue(id: number, data: any): Promise<void> {
    mockState.setIssuesLoading(true);
    mockState.setIssuesError(null);

    try {
      const response = await mockAPIClient.put(`/api/issues/${id}`, data);

      if (response.ok) {
        const updatedIssue = response.data;
        mockState.updateIssue(id, updatedIssue);
      } else {
        mockState.setIssuesError(response.data.error || 'Failed to update issue');
      }
    } catch (error: any) {
      mockState.setIssuesError(error.message || 'Failed to update issue');
    } finally {
      mockState.setIssuesLoading(false);
    }
  }

  async deleteIssue(id: number): Promise<void> {
    mockState.setIssuesLoading(true);
    mockState.setIssuesError(null);

    try {
      const response = await mockAPIClient.delete(`/api/issues/${id}`);

      if (response.ok) {
        mockState.removeIssue(id);
      } else {
        mockState.setIssuesError(response.data.error || 'Failed to delete issue');
      }
    } catch (error: any) {
      mockState.setIssuesError(error.message || 'Failed to delete issue');
    } finally {
      mockState.setIssuesLoading(false);
    }
  }

  getIssues(): any[] {
    return mockState.getIssuesState().issues;
  }

  getCurrentIssue(): any | null {
    return mockState.getIssuesState().currentIssue;
  }

  isLoading(): boolean {
    return mockState.getIssuesState().isLoading;
  }

  getError(): string | null {
    return mockState.getIssuesState().error;
  }
}

// Mock comments context
class MockCommentsContext {
  async loadComments(issueId: number): Promise<void> {
    mockState.setCommentsLoading(true);
    mockState.setCommentsError(null);

    try {
      const response = await mockAPIClient.get(`/api/issues/${issueId}/comments`);

      if (response.ok) {
        const { comments } = response.data;
        mockState.setComments(comments);
      } else {
        mockState.setCommentsError(response.data.error || 'Failed to load comments');
      }
    } catch (error: any) {
      mockState.setCommentsError(error.message || 'Failed to load comments');
    } finally {
      mockState.setCommentsLoading(false);
    }
  }

  async createComment(issueId: number, content: string): Promise<void> {
    mockState.setCommentsLoading(true);
    mockState.setCommentsError(null);

    try {
      const response = await mockAPIClient.post(`/api/issues/${issueId}/comments`, {
        content
      });

      if (response.ok) {
        const comment = response.data;
        mockState.addComment(comment);
      } else {
        mockState.setCommentsError(response.data.error || 'Failed to create comment');
      }
    } catch (error: any) {
      mockState.setCommentsError(error.message || 'Failed to create comment');
    } finally {
      mockState.setCommentsLoading(false);
    }
  }

  async updateComment(id: number, content: string): Promise<void> {
    mockState.setCommentsLoading(true);
    mockState.setCommentsError(null);

    try {
      const response = await mockAPIClient.put(`/api/comments/${id}`, {
        content
      });

      if (response.ok) {
        const updatedComment = response.data;
        mockState.updateComment(id, updatedComment);
      } else {
        mockState.setCommentsError(response.data.error || 'Failed to update comment');
      }
    } catch (error: any) {
      mockState.setCommentsError(error.message || 'Failed to update comment');
    } finally {
      mockState.setCommentsLoading(false);
    }
  }

  async deleteComment(id: number): Promise<void> {
    mockState.setCommentsLoading(true);
    mockState.setCommentsError(null);

    try {
      const response = await mockAPIClient.delete(`/api/comments/${id}`);

      if (response.ok) {
        mockState.removeComment(id);
      } else {
        mockState.setCommentsError(response.data.error || 'Failed to delete comment');
      }
    } catch (error: any) {
      mockState.setCommentsError(error.message || 'Failed to delete comment');
    } finally {
      mockState.setCommentsLoading(false);
    }
  }

  getComments(): any[] {
    return mockState.getCommentsState().comments;
  }

  isLoading(): boolean {
    return mockState.getCommentsState().isLoading;
  }

  getError(): string | null {
    return mockState.getCommentsState().error;
  }
}

// Global mock app instances
const mockAppManager = new MockAppManager();
const mockAuthContext = new MockAuthContext();
const mockIssuesContext = new MockIssuesContext();
const mockCommentsContext = new MockCommentsContext();

// Export mock app context interface
export const mockApp: MockAppContext = {
  auth: {
    get user() {
      return mockAuthContext.getCurrentUser();
    },
    get token() {
      return mockAuthContext.getToken();
    },
    get isAuthenticated() {
      return mockAuthContext.isAuthenticated();
    },
    login: (username: string, password: string) => mockAuthContext.login(username, password),
    logout: () => mockAuthContext.logout()
  },
  issues: {
    get issues() {
      return mockIssuesContext.getIssues();
    },
    get currentIssue() {
      return mockIssuesContext.getCurrentIssue();
    },
    loadIssues: (filters?: any) => mockIssuesContext.loadIssues(filters),
    loadIssue: (id: number) => mockIssuesContext.loadIssue(id),
    createIssue: (data: any) => mockIssuesContext.createIssue(data),
    updateIssue: (id: number, data: any) => mockIssuesContext.updateIssue(id, data),
    deleteIssue: (id: number) => mockIssuesContext.deleteIssue(id)
  },
  comments: {
    get comments() {
      return mockCommentsContext.getComments();
    },
    loadComments: (issueId: number) => mockCommentsContext.loadComments(issueId),
    createComment: (issueId: number, content: string) =>
      mockCommentsContext.createComment(issueId, content),
    updateComment: (id: number, content: string) =>
      mockCommentsContext.updateComment(id, content),
    deleteComment: (id: number) => mockCommentsContext.deleteComment(id)
  },
  router: {
    get location() {
      return mockRouter.location;
    },
    navigate: (path: string) => navigateTo(path),
    get params() {
      return mockRouter.params;
    }
  }
};

// Helper function to reset mock app
export function resetMockApp(): void {
  mockAppManager.reset();
  mockState.reset();
  mockRouter.reset();
  mockAPIClient.setToken(null);
}

// Export individual contexts for direct access
export { mockAuthContext, mockIssuesContext, mockCommentsContext };