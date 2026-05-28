/**
 * Mock State Management for Frontend Testing
 * Simulates React Context/State behavior for frontend tests
 */

export interface MockUser {
  id: number;
  username: string;
  email?: string;
}

export interface MockAuthState {
  user: MockUser | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  error: string | null;
}

export interface MockIssue {
  id: number;
  title: string;
  description: string;
  status: 'open' | 'in_progress' | 'resolved' | 'closed';
  created_by: number;
  created_at: string;
  updated_at: string;
}

export interface MockComment {
  id: number;
  issue_id: number;
  content: string;
  created_by: number;
  created_at: string;
  updated_at: string;
}

export interface MockIssuesState {
  issues: MockIssue[];
  currentIssue: MockIssue | null;
  isLoading: boolean;
  error: string | null;
  filter: {
    status?: string;
    search?: string;
    author?: number;
  };
}

export interface MockCommentsState {
  comments: MockComment[];
  isLoading: boolean;
  error: string | null;
}

export interface MockAppState {
  auth: MockAuthState;
  issues: MockIssuesState;
  comments: MockCommentsState;
}

class MockStateManager {
  private state: MockAppState;

  constructor() {
    this.state = {
      auth: {
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
        error: null
      },
      issues: {
        issues: [],
        currentIssue: null,
        isLoading: false,
        error: null,
        filter: {}
      },
      comments: {
        comments: [],
        isLoading: false,
        error: null
      }
    };
  }

  getState(): MockAppState {
    return { ...this.state };
  }

  getAuthState(): MockAuthState {
    return { ...this.state.auth };
  }

  getIssuesState(): MockIssuesState {
    return { ...this.state.issues };
  }

  getCommentsState(): MockCommentsState {
    return { ...this.state.comments };
  }

  // Auth actions
  setAuthUser(user: MockUser | null): void {
    this.state.auth.user = user;
    this.state.auth.isAuthenticated = user !== null;
  }

  setAuthToken(token: string | null): void {
    this.state.auth.token = token;
  }

  setAuthLoading(isLoading: boolean): void {
    this.state.auth.isLoading = isLoading;
  }

  setAuthError(error: string | null): void {
    this.state.auth.error = error;
  }

  login(user: MockUser, token: string): void {
    this.state.auth.user = user;
    this.state.auth.token = token;
    this.state.auth.isAuthenticated = true;
    this.state.auth.isLoading = false;
    this.state.auth.error = null;
  }

  logout(): void {
    this.state.auth.user = null;
    this.state.auth.token = null;
    this.state.auth.isAuthenticated = false;
    this.state.auth.isLoading = false;
    this.state.auth.error = null;
  }

  // Issues actions
  setIssues(issues: MockIssue[]): void {
    this.state.issues.issues = issues;
  }

  setCurrentIssue(issue: MockIssue | null): void {
    this.state.issues.currentIssue = issue;
  }

  setIssuesLoading(isLoading: boolean): void {
    this.state.issues.isLoading = isLoading;
  }

  setIssuesError(error: string | null): void {
    this.state.issues.error = error;
  }

  setIssuesFilter(filter: Partial<MockIssuesState['filter']>): void {
    this.state.issues.filter = { ...this.state.issues.filter, ...filter };
  }

  addIssue(issue: MockIssue): void {
    this.state.issues.issues = [...this.state.issues.issues, issue];
  }

  updateIssue(issueId: number, updates: Partial<MockIssue>): void {
    this.state.issues.issues = this.state.issues.issues.map(issue =>
      issue.id === issueId ? { ...issue, ...updates } : issue
    );

    if (this.state.issues.currentIssue?.id === issueId) {
      this.state.issues.currentIssue = {
        ...this.state.issues.currentIssue,
        ...updates
      };
    }
  }

  removeIssue(issueId: number): void {
    this.state.issues.issues = this.state.issues.issues.filter(
      issue => issue.id !== issueId
    );

    if (this.state.issues.currentIssue?.id === issueId) {
      this.state.issues.currentIssue = null;
    }
  }

  // Comments actions
  setComments(comments: MockComment[]): void {
    this.state.comments.comments = comments;
  }

  setCommentsLoading(isLoading: boolean): void {
    this.state.comments.isLoading = isLoading;
  }

  setCommentsError(error: string | null): void {
    this.state.comments.error = error;
  }

  addComment(comment: MockComment): void {
    this.state.comments.comments = [...this.state.comments.comments, comment];
  }

  updateComment(commentId: number, updates: Partial<MockComment>): void {
    this.state.comments.comments = this.state.comments.comments.map(comment =>
      comment.id === commentId ? { ...comment, ...updates } : comment
    );
  }

  removeComment(commentId: number): void {
    this.state.comments.comments = this.state.comments.comments.filter(
      comment => comment.id !== commentId
    );
  }

  reset(): void {
    this.state = {
      auth: {
        user: null,
        token: null,
        isAuthenticated: false,
        isLoading: false,
        error: null
      },
      issues: {
        issues: [],
        currentIssue: null,
        isLoading: false,
        error: null,
        filter: {}
      },
      comments: {
        comments: [],
        isLoading: false,
        error: null
      }
    };
  }
}

// Global mock state manager instance
const mockStateManager = new MockStateManager();

// Export mock state interface
export const mockState = {
  getState: () => mockStateManager.getState(),
  getAuthState: () => mockStateManager.getAuthState(),
  getIssuesState: () => mockStateManager.getIssuesState(),
  getCommentsState: () => mockStateManager.getCommentsState(),

  // Auth
  setAuthUser: (user: MockUser | null) => mockStateManager.setAuthUser(user),
  setAuthToken: (token: string | null) => mockStateManager.setAuthToken(token),
  setAuthLoading: (isLoading: boolean) => mockStateManager.setAuthLoading(isLoading),
  setAuthError: (error: string | null) => mockStateManager.setAuthError(error),
  login: (user: MockUser, token: string) => mockStateManager.login(user, token),
  logout: () => mockStateManager.logout(),

  // Issues
  setIssues: (issues: MockIssue[]) => mockStateManager.setIssues(issues),
  setCurrentIssue: (issue: MockIssue | null) => mockStateManager.setCurrentIssue(issue),
  setIssuesLoading: (isLoading: boolean) => mockStateManager.setIssuesLoading(isLoading),
  setIssuesError: (error: string | null) => mockStateManager.setIssuesError(error),
  setIssuesFilter: (filter: Partial<MockIssuesState['filter']>) =>
    mockStateManager.setIssuesFilter(filter),
  addIssue: (issue: MockIssue) => mockStateManager.addIssue(issue),
  updateIssue: (issueId: number, updates: Partial<MockIssue>) =>
    mockStateManager.updateIssue(issueId, updates),
  removeIssue: (issueId: number) => mockStateManager.removeIssue(issueId),

  // Comments
  setComments: (comments: MockComment[]) => mockStateManager.setComments(comments),
  setCommentsLoading: (isLoading: boolean) => mockStateManager.setCommentsLoading(isLoading),
  setCommentsError: (error: string | null) => mockStateManager.setCommentsError(error),
  addComment: (comment: MockComment) => mockStateManager.addComment(comment),
  updateComment: (commentId: number, updates: Partial<MockComment>) =>
    mockStateManager.updateComment(commentId, updates),
  removeComment: (commentId: number) => mockStateManager.removeComment(commentId)
};

// Helper function to reset mock state
export function resetMockState(): void {
  mockStateManager.reset();
}

// Helper function to create mock user
export function createMockUser(overrides: Partial<MockUser> = {}): MockUser {
  return {
    id: 1,
    username: 'testuser',
    email: 'test@example.com',
    ...overrides
  };
}

// Helper function to create mock issue
export function createMockIssue(overrides: Partial<MockIssue> = {}): MockIssue {
  return {
    id: 1,
    title: 'Test Issue',
    description: 'This is a test issue',
    status: 'open',
    created_by: 1,
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    ...overrides
  };
}

// Helper function to create mock comment
export function createMockComment(overrides: Partial<MockComment> = {}): MockComment {
  return {
    id: 1,
    issue_id: 1,
    content: 'This is a test comment',
    created_by: 1,
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    ...overrides
  };
}