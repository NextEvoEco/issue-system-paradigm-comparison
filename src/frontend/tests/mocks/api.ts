/**
 * Mock API Client for Frontend Tests
 *
 * This file provides mock implementations of API calls to ensure
 * tests can run without requiring the actual backend server.
 */

import { vi } from 'vitest';

// Mock types based on SRS and SDS specifications
export interface User {
  id: number;
  username: string;
  created_at: string;
}

export interface Session {
  token: string;
  user_id: number;
  expires_at: string;
}

export interface Issue {
  id: number;
  title: string;
  description: string | null;
  status: 'Open' | 'In Progress' | 'Done';
  priority: 'Low' | 'Medium' | 'High';
  assignee_id: number | null;
  reporter_id: number;
  created_at: string;
  updated_at: string;
}

export interface Comment {
  id: number;
  issue_id: number;
  user_id: number;
  content: string;
  created_at: string;
}

export interface AuthResponse {
  token: string;
  user: User;
}

export interface IssueListResponse {
  issues: Issue[];
  total: number;
}

// In-memory mock data storage
const mockUsers: User[] = [
  { id: 1, username: 'testuser', created_at: '2024-01-01T00:00:00Z' },
  { id: 2, username: 'admin', created_at: '2024-01-01T00:00:00Z' }
];

const mockSessions: Session[] = [];

const mockIssues: Issue[] = [
  {
    id: 1,
    title: 'Test Issue 1',
    description: 'This is a test issue',
    status: 'Open',
    priority: 'Medium',
    assignee_id: 1,
    reporter_id: 1,
    created_at: '2024-01-01T00:00:00Z',
    updated_at: '2024-01-01T00:00:00Z'
  },
  {
    id: 2,
    title: 'Test Issue 2',
    description: 'Another test issue',
    status: 'In Progress',
    priority: 'High',
    assignee_id: 2,
    reporter_id: 1,
    created_at: '2024-01-02T00:00:00Z',
    updated_at: '2024-01-02T00:00:00Z'
  }
];

const mockComments: Comment[] = [
  {
    id: 1,
    issue_id: 1,
    user_id: 1,
    content: 'This is a test comment',
    created_at: '2024-01-01T00:00:00Z'
  }
];

// Password storage for mock authentication (username -> password)
const mockPasswords: Map<string, string> = new Map();
// Initialize default passwords for mock users
mockPasswords.set('testuser', 'password123');
mockPasswords.set('admin', 'admin123');

// Mock API functions
export const mockApiClient = {
  // Authentication API
  register: vi.fn(async (username: string, password: string): Promise<AuthResponse> => {
    const existingUserIndex = mockUsers.findIndex(u => u.username === username);
    if (existingUserIndex !== -1) {
      const existingUser = mockUsers[existingUserIndex];
      // If user is a default mock user (created at '2024-01-01T00:00:00Z'), remove it first to allow fresh registration
      if (existingUser.created_at === '2024-01-01T00:00:00Z') {
        mockUsers.splice(existingUserIndex, 1);
        mockPasswords.delete(username);
      } else {
        throw new Error('Username already exists');
      }
    }

    const newUser: User = {
      id: mockUsers.length > 0 ? Math.max(...mockUsers.map(u => u.id)) + 1 : 1,
      username,
      created_at: new Date().toISOString()
    };
    mockUsers.push(newUser);

    // Store password for login validation
    mockPasswords.set(username, password);

    const session: Session = {
      token: `mock-token-${Date.now()}`,
      user_id: newUser.id,
      expires_at: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString()
    };
    mockSessions.push(session);

    return { token: session.token, user: newUser };
  }),

  login: vi.fn(async (username: string, password: string): Promise<AuthResponse> => {
    const user = mockUsers.find(u => u.username === username);
    if (!user) {
      throw new Error('Invalid credentials');
    }

    // Validate password
    const storedPassword = mockPasswords.get(username);
    if (storedPassword !== password) {
      throw new Error('Invalid credentials');
    }

    const session: Session = {
      token: `mock-token-${Date.now()}`,
      user_id: user.id,
      expires_at: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString()
    };
    mockSessions.push(session);

    return { token: session.token, user };
  }),

  logout: vi.fn(async (): Promise<void> => {
    // Clear mock sessions
    mockSessions.length = 0;
  }),

  getCurrentUser: vi.fn(async (): Promise<User> => {
    if (mockSessions.length === 0) {
      throw new Error('Not authenticated');
    }
    const session = mockSessions[mockSessions.length - 1];
    const user = mockUsers.find(u => u.id === session.user_id);
    if (!user) {
      throw new Error('User not found');
    }
    return user;
  }),

  // Issue API
  listIssues: vi.fn(async (params?: { status?: string; search?: string }): Promise<IssueListResponse> => {
    let filteredIssues = [...mockIssues];

    if (params?.status) {
      filteredIssues = filteredIssues.filter(i => i.status === params.status);
    }

    if (params?.search) {
      const searchLower = params.search.toLowerCase();
      filteredIssues = filteredIssues.filter(i =>
        i.title.toLowerCase().includes(searchLower)
      );
    }

    return { issues: filteredIssues, total: filteredIssues.length };
  }),

  getIssue: vi.fn(async (id: number): Promise<Issue> => {
    const issue = mockIssues.find(i => i.id === id);
    if (!issue) {
      throw new Error('Issue not found');
    }
    return issue;
  }),

  createIssue: vi.fn(async (data: {
    title: string;
    description?: string;
    status?: string;
    priority?: string;
    assignee_id?: number;
  }): Promise<Issue> => {
    const newIssue: Issue = {
      id: mockIssues.length + 1,
      title: data.title,
      description: data.description || null,
      status: (data.status as Issue['status']) || 'Open',
      priority: (data.priority as Issue['priority']) || 'Medium',
      assignee_id: data.assignee_id || null,
      reporter_id: 1, // Mock current user
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString()
    };
    mockIssues.push(newIssue);
    return newIssue;
  }),

  updateIssue: vi.fn(async (id: number, data: Partial<Issue>): Promise<Issue> => {
    const issueIndex = mockIssues.findIndex(i => i.id === id);
    if (issueIndex === -1) {
      throw new Error('Issue not found');
    }

    mockIssues[issueIndex] = {
      ...mockIssues[issueIndex],
      ...data,
      updated_at: new Date().toISOString()
    };

    return mockIssues[issueIndex];
  }),

  deleteIssue: vi.fn(async (id: number): Promise<void> => {
    const issueIndex = mockIssues.findIndex(i => i.id === id);
    if (issueIndex === -1) {
      throw new Error('Issue not found');
    }

    // Cascade delete comments
    const commentIndex = mockComments.findIndex(c => c.issue_id === id);
    if (commentIndex !== -1) {
      mockComments.splice(commentIndex, 1);
    }

    mockIssues.splice(issueIndex, 1);
  }),

  // Comment API
  listComments: vi.fn(async (issueId: number): Promise<Comment[]> => {
    return mockComments.filter(c => c.issue_id === issueId);
  }),

  createComment: vi.fn(async (issueId: number, content: string): Promise<Comment> => {
    const newComment: Comment = {
      id: mockComments.length + 1,
      issue_id: issueId,
      user_id: 1, // Mock current user
      content,
      created_at: new Date().toISOString()
    };
    mockComments.push(newComment);
    return newComment;
  })
};

// Reset function for test isolation
export const resetMocks = (): void => {
  mockApiClient.register.mockClear();
  mockApiClient.login.mockClear();
  mockApiClient.logout.mockClear();
  mockApiClient.getCurrentUser.mockClear();
  mockApiClient.listIssues.mockClear();
  mockApiClient.getIssue.mockClear();
  mockApiClient.createIssue.mockClear();
  mockApiClient.updateIssue.mockClear();
  mockApiClient.deleteIssue.mockClear();
  mockApiClient.listComments.mockClear();
  mockApiClient.createComment.mockClear();

  // Clear password map
  mockPasswords.clear();

  // Clear and reinitialize users for login tests
  mockUsers.length = 0;
  mockUsers.push(
    { id: 1, username: 'testuser', created_at: '2024-01-01T00:00:00Z' },
    { id: 2, username: 'admin', created_at: '2024-01-01T00:00:00Z' }
  );
  mockPasswords.set('testuser', 'password123');
  mockPasswords.set('admin', 'admin123');

  // Clear data but keep initial mock data
  mockSessions.length = 0;
  mockIssues.length = 0;
  mockComments.length = 0;
  mockIssues.push(
    {
      id: 1,
      title: 'Test Issue 1',
      description: 'This is a test issue',
      status: 'Open',
      priority: 'Medium',
      assignee_id: 1,
      reporter_id: 1,
      created_at: '2024-01-01T00:00:00Z',
      updated_at: '2024-01-01T00:00:00Z'
    },
    {
      id: 2,
      title: 'Test Issue 2',
      description: 'Another test issue',
      status: 'In Progress',
      priority: 'High',
      assignee_id: 2,
      reporter_id: 1,
      created_at: '2024-01-02T00:00:00Z',
      updated_at: '2024-01-02T00:00:00Z'
    }
  );
  mockComments.push(
    {
      id: 1,
      issue_id: 1,
      user_id: 1,
      content: 'This is a test comment',
      created_at: '2024-01-01T00:00:00Z'
    }
  );
};

export default mockApiClient;
