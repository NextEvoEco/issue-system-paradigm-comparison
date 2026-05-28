/**
 * Mock API Implementation for Frontend Testing
 * Simulates backend API responses for frontend tests
 */

export interface MockResponse<T = any> {
  data: T;
  status: number;
  ok: boolean;
  headers: Record<string, string>;
}

export interface MockError {
  error: string;
  detail?: string;
  status_code?: number;
}

// Mock storage for in-memory database
class MockDatabase {
  private storage: Record<string, any[]> = {
    users: [],
    issues: [],
    comments: [],
    sessions: []
  };

  private nextId: Record<string, number> = {
    users: 1,
    issues: 1,
    comments: 1,
    sessions: 1
  };

  add(table: string, data: any): any {
    if (!this.storage[table]) {
      throw new Error(`Table '${table}' does not exist`);
    }

    const record = {
      ...data,
      id: data.id || this.nextId[table]++,
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString()
    };

    this.storage[table].push(record);
    return record;
  }

  get(table: string, id: number): any | null {
    if (!this.storage[table]) return null;
    return this.storage[table].find(r => r.id === id) || null;
  }

  find(table: string, filters: Record<string, any> = {}): any[] {
    if (!this.storage[table]) return [];

    let results = [...this.storage[table]];

    Object.entries(filters).forEach(([key, value]) => {
      results = results.filter(r => r[key] === value);
    });

    return results;
  }

  update(table: string, id: number, data: any): any | null {
    if (!this.storage[table]) return null;

    const index = this.storage[table].findIndex(r => r.id === id);
    if (index === -1) return null;

    const updated = {
      ...this.storage[table][index],
      ...data,
      updated_at: new Date().toISOString()
    };

    this.storage[table][index] = updated;
    return updated;
  }

  delete(table: string, id: number): boolean {
    if (!this.storage[table]) return false;

    const index = this.storage[table].findIndex(r => r.id === id);
    if (index === -1) return false;

    this.storage[table].splice(index, 1);
    return true;
  }

  clear(table?: string): void {
    if (table) {
      if (this.storage[table]) {
        this.storage[table] = [];
      }
    } else {
      Object.keys(this.storage).forEach(key => {
        this.storage[key] = [];
      });
    }
  }
}

// Global mock database instance
const mockDb = new MockDatabase();

// Mock API client
export class MockAPIClient {
  private baseUrl: string;
  private token: string | null = null;

  constructor(baseUrl: string = 'http://localhost:8000') {
    this.baseUrl = baseUrl;
  }

  setToken(token: string | null): void {
    this.token = token;
  }

  getToken(): string | null {
    return this.token;
  }

  private getHeaders(): Record<string, string> {
    const headers: Record<string, string> = {
      'Content-Type': 'application/json'
    };

    if (this.token) {
      headers['Authorization'] = `Bearer ${this.token}`;
    }

    return headers;
  }

  async get<T>(path: string): Promise<MockResponse<T>> {
    const url = `${this.baseUrl}${path}`;

    // Simulate network delay
    await this.delay(10);

    // Handle different endpoints
    if (path === '/api/issues') {
      const issues = mockDb.find('issues');
      return {
        data: { issues, count: issues.length },
        status: 200,
        ok: true,
        headers: {}
      };
    }

    if (path.match(/^\/api\/issues\/\d+$/)) {
      const id = parseInt(path.split('/').pop() || '0');
      const issue = mockDb.get('issues', id);

      if (!issue) {
        return {
          data: { error: 'Issue not found' },
          status: 404,
          ok: false,
          headers: {}
        };
      }

      const comments = mockDb.find('issue_comments', { issue_id: id });

      return {
        data: { issue, comments },
        status: 200,
        ok: true,
        headers: {}
      };
    }

    if (path === '/api/auth/validate') {
      if (!this.token) {
        return {
          data: { valid: false },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const session = mockDb.find('sessions', { token: this.token })[0];
      if (!session) {
        return {
          data: { valid: false },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const user = mockDb.get('users', session.user_id);
      return {
        data: {
          valid: true,
          user: {
            id: user.id,
            username: user.username
          }
        },
        status: 200,
        ok: true,
        headers: {}
      };
    }

    return {
      data: { error: 'Not found' },
      status: 404,
      ok: false,
      headers: {}
    };
  }

  async post<T>(path: string, body: any): Promise<MockResponse<T>> {
    const url = `${this.baseUrl}${path}`;

    // Simulate network delay
    await this.delay(10);

    if (path === '/api/auth/register') {
      const { username, password, email } = body;

      // Validate username
      if (!username || username.length < 3 || username.length > 30) {
        return {
          data: { error: 'Invalid username' },
          status: 400,
          ok: false,
          headers: {}
        };
      }

      // Check if username exists
      const existingUser = mockDb.find('users', { username })[0];
      if (existingUser) {
        return {
          data: { error: 'Username already exists' },
          status: 400,
          ok: false,
          headers: {}
        };
      }

      // Create user
      const user = mockDb.add('users', {
        username,
        password: this.hashPassword(password),
        email: email || `${username}@example.com`
      });

      return {
        data: {
          id: user.id,
          username: user.username,
          email: user.email,
          created_at: user.created_at
        },
        status: 201,
        ok: true,
        headers: {}
      };
    }

    if (path === '/api/auth/login') {
      const { username, password } = body;

      const user = mockDb.find('users', { username })[0];
      if (!user || user.password !== this.hashPassword(password)) {
        return {
          data: { error: 'Invalid credentials' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      // Create session
      const session = mockDb.add('sessions', {
        user_id: user.id,
        token: this.generateToken(),
        expires_at: new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString()
      });

      this.setToken(session.token);

      return {
        data: {
          token: session.token,
          user: {
            id: user.id,
            username: user.username
          },
          expires_at: session.expires_at
        },
        status: 200,
        ok: true,
        headers: {}
      };
    }

    if (path === '/api/auth/logout') {
      this.setToken(null);
      return {
        data: { message: 'Logged out successfully' },
        status: 200,
        ok: true,
        headers: {}
      };
    }

    if (path === '/api/issues') {
      if (!this.token) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const session = mockDb.find('sessions', { token: this.token })[0];
      if (!session) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const issue = mockDb.add('issues', {
        title: body.title,
        description: body.description,
        status: body.status || 'open',
        created_by: session.user_id
      });

      return {
        data: issue,
        status: 201,
        ok: true,
        headers: {}
      };
    }

    if (path.match(/^\/api\/issues\/\d+\/comments$/)) {
      const issueId = parseInt(path.split('/')[3]);
      const { content } = body;

      if (!this.token) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const session = mockDb.find('sessions', { token: this.token })[0];
      if (!session) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const comment = mockDb.add('issue_comments', {
        issue_id: issueId,
        content,
        created_by: session.user_id
      });

      return {
        data: comment,
        status: 201,
        ok: true,
        headers: {}
      };
    }

    return {
      data: { error: 'Not found' },
      status: 404,
      ok: false,
      headers: {}
    };
  }

  async put<T>(path: string, body: any): Promise<MockResponse<T>> {
    const url = `${this.baseUrl}${path}`;

    // Simulate network delay
    await this.delay(10);

    if (path.match(/^\/api\/issues\/\d+$/)) {
      const id = parseInt(path.split('/').pop() || '0');

      if (!this.token) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const session = mockDb.find('sessions', { token: this.token })[0];
      if (!session) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const issue = mockDb.get('issues', id);
      if (!issue) {
        return {
          data: { error: 'Issue not found' },
          status: 404,
          ok: false,
          headers: {}
        };
      }

      // Check permissions
      if (issue.created_by !== session.user_id) {
        return {
          data: { error: 'Permission denied' },
          status: 403,
          ok: false,
          headers: {}
        };
      }

      const updated = mockDb.update('issues', id, body);
      return {
        data: updated,
        status: 200,
        ok: true,
        headers: {}
      };
    }

    if (path.match(/^\/api\/comments\/\d+$/)) {
      const id = parseInt(path.split('/').pop() || '0');

      if (!this.token) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const session = mockDb.find('sessions', { token: this.token })[0];
      if (!session) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const comment = mockDb.get('issue_comments', id);
      if (!comment) {
        return {
          data: { error: 'Comment not found' },
          status: 404,
          ok: false,
          headers: {}
        };
      }

      // Check permissions
      if (comment.created_by !== session.user_id) {
        return {
          data: { error: 'Permission denied' },
          status: 403,
          ok: false,
          headers: {}
        };
      }

      const updated = mockDb.update('issue_comments', id, body);
      return {
        data: updated,
        status: 200,
        ok: true,
        headers: {}
      };
    }

    return {
      data: { error: 'Not found' },
      status: 404,
      ok: false,
      headers: {}
    };
  }

  async delete<T>(path: string): Promise<MockResponse<T>> {
    const url = `${this.baseUrl}${path}`;

    // Simulate network delay
    await this.delay(10);

    if (path.match(/^\/api\/issues\/\d+$/)) {
      const id = parseInt(path.split('/').pop() || '0');

      if (!this.token) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const session = mockDb.find('sessions', { token: this.token })[0];
      if (!session) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const issue = mockDb.get('issues', id);
      if (!issue) {
        return {
          data: { error: 'Issue not found' },
          status: 404,
          ok: false,
          headers: {}
        };
      }

      // Check permissions
      if (issue.created_by !== session.user_id) {
        return {
          data: { error: 'Permission denied' },
          status: 403,
          ok: false,
          headers: {}
        };
      }

      const deleted = mockDb.delete('issues', id);
      if (deleted) {
        return {
          data: { message: 'Issue deleted' },
          status: 200,
          ok: true,
          headers: {}
        };
      }
    }

    if (path.match(/^\/api\/comments\/\d+$/)) {
      const id = parseInt(path.split('/').pop() || '0');

      if (!this.token) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const session = mockDb.find('sessions', { token: this.token })[0];
      if (!session) {
        return {
          data: { error: 'Authentication required' },
          status: 401,
          ok: false,
          headers: {}
        };
      }

      const comment = mockDb.get('issue_comments', id);
      if (!comment) {
        return {
          data: { error: 'Comment not found' },
          status: 404,
          ok: false,
          headers: {}
        };
      }

      // Check permissions
      if (comment.created_by !== session.user_id) {
        return {
          data: { error: 'Permission denied' },
          status: 403,
          ok: false,
          headers: {}
        };
      }

      const deleted = mockDb.delete('issue_comments', id);
      if (deleted) {
        return {
          data: { message: 'Comment deleted' },
          status: 200,
          ok: true,
          headers: {}
        };
      }
    }

    return {
      data: { error: 'Not found' },
      status: 404,
      ok: false,
      headers: {}
    };
  }

  private delay(ms: number): Promise<void> {
    return new Promise(resolve => setTimeout(resolve, ms));
  }

  private hashPassword(password: string): string {
    // Simple hash simulation (not secure, just for testing)
    return password.split('').reverse().join('');
  }

  private generateToken(): string {
    return Math.random().toString(36).substring(2, 15) +
           Math.random().toString(36).substring(2, 15);
  }
}

// Global mock API client instance
export const mockAPIClient = new MockAPIClient();

// Export mock database for direct access in tests
export { mockDb };

// Helper function to reset mock state
export function resetMockAPI(): void {
  mockDb.clear();
  mockAPIClient.setToken(null);
}