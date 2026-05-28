/**
 * Integration Tests for Authentication System
 * Trace IDs: TEST-FE-INT-001, TEST-FE-INT-002, TEST-FE-INT-003
 *
 * Corresponds to STS-TC-INT-001, STS-TC-INT-002, STS-TC-INT-003
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { mockAPIClient, mockState, resetMockAPI, resetMockState } from '../mocks/api';
import { mockApp } from '../mocks/app';
import { createMockUser } from '../mocks/state';

// TEST-FE-INT-001: User Registration Integration (STS-TC-INT-001)
describe('User Registration Integration', () => {
  beforeEach(() => {
    resetMockAPI();
    resetMockState();
  });

  afterEach(() => {
    resetMockAPI();
    resetMockState();
  });

  it('should successfully register a new user', async () => {
    const userData = {
      username: 'newuser',
      password: 'Password123',
      email: 'newuser@example.com'
    };

    const response = await mockAPIClient.post('/api/auth/register', userData);

    expect(response.ok).toBe(true);
    expect(response.status).toBe(201);
    expect(response.data.id).toBeDefined();
    expect(response.data.username).toBe(userData.username);
    expect(response.data.email).toBe(userData.email);
  });

  it('should fail registration with duplicate username', async () => {
    // First registration
    await mockAPIClient.post('/api/auth/register', {
      username: 'testuser',
      password: 'Password123',
      email: 'test@example.com'
    });

    // Try to register with same username
    const response = await mockAPIClient.post('/api/auth/register', {
      username: 'testuser',
      password: 'DifferentPassword123',
      email: 'different@example.com'
    });

    expect(response.ok).toBe(false);
    expect(response.status).toBe(400);
    expect(response.data.error).toContain('already exists');
  });

  it('should fail registration with invalid data', async () => {
    const response = await mockAPIClient.post('/api/auth/register', {
      username: 'ab', // Too short
      password: 'Pass123'
    });

    expect(response.ok).toBe(false);
    expect(response.status).toBe(400);
    expect(response.data.error).toBeDefined();
  });
});

// TEST-FE-INT-002: User Login Integration (STS-TC-INT-002)
describe('User Login Integration', () => {
  beforeEach(() => {
    resetMockAPI();
    resetMockState();
  });

  afterEach(() => {
    resetMockAPI();
    resetMockState();
  });

  it('should successfully login user', async () => {
    // Register user first
    await mockAPIClient.post('/api/auth/register', {
      username: 'testuser',
      password: 'Password123',
      email: 'test@example.com'
    });

    // Login
    const response = await mockAPIClient.post('/api/auth/login', {
      username: 'testuser',
      password: 'Password123'
    });

    expect(response.ok).toBe(true);
    expect(response.status).toBe(200);
    expect(response.data.token).toBeDefined();
    expect(response.data.user.username).toBe('testuser');

    // Verify token is stored
    expect(mockAPIClient.getToken()).toBe(response.data.token);
  });

  it('should fail login with invalid credentials', async () => {
    // Register user
    await mockAPIClient.post('/api/auth/register', {
      username: 'testuser',
      password: 'CorrectPassword123',
      email: 'test@example.com'
    });

    // Try login with wrong password
    const response = await mockAPIClient.post('/api/auth/login', {
      username: 'testuser',
      password: 'WrongPassword123'
    });

    expect(response.ok).toBe(false);
    expect(response.status).toBe(401);
    expect(response.data.error).toContain('Invalid credentials');
  });

  it('should fail login with non-existent user', async () => {
    const response = await mockAPIClient.post('/api/auth/login', {
      username: 'nonexistent',
      password: 'Password123'
    });

    expect(response.ok).toBe(false);
    expect(response.status).toBe(401);
    expect(response.data.error).toContain('Invalid credentials');
  });
});

// TEST-FE-INT-003: Session Management Integration (STS-TC-INT-003)
describe('Session Management Integration', () => {
  beforeEach(() => {
    resetMockAPI();
    resetMockState();
  });

  afterEach(() => {
    resetMockAPI();
    resetMockState();
  });

  it('should validate active session', async () => {
    // Login user
    const loginResponse = await mockAPIClient.post('/api/auth/login', {
      username: 'testuser',
      password: 'Password123'
    });

    const token = loginResponse.data.token;
    mockAPIClient.setToken(token);

    // Validate session
    const response = await mockAPIClient.get('/api/auth/validate');

    expect(response.ok).toBe(true);
    expect(response.status).toBe(200);
    expect(response.data.valid).toBe(true);
    expect(response.data.user.username).toBe('testuser');
  });

  it('should fail validation without token', async () => {
    mockAPIClient.setToken(null);

    const response = await mockAPIClient.get('/api/auth/validate');

    expect(response.ok).toBe(false);
    expect(response.status).toBe(401);
    expect(response.data.valid).toBe(false);
  });

  it('should fail validation with invalid token', async () => {
    mockAPIClient.setToken('invalid_token_123');

    const response = await mockAPIClient.get('/api/auth/validate');

    expect(response.ok).toBe(false);
    expect(response.status).toBe(401);
    expect(response.data.valid).toBe(false);
  });

  it('should logout and destroy session', async () => {
    // Login user
    const loginResponse = await mockAPIClient.post('/api/auth/login', {
      username: 'testuser',
      password: 'Password123'
    });

    const token = loginResponse.data.token;
    mockAPIClient.setToken(token);

    // Logout
    const logoutResponse = await mockAPIClient.post('/api/auth/logout', {});

    expect(logoutResponse.ok).toBe(true);
    expect(logoutResponse.data.message).toContain('Logged out');

    // Verify token is cleared
    expect(mockAPIClient.getToken()).toBeNull();

    // Verify session is no longer valid
    const validateResponse = await mockAPIClient.get('/api/auth/validate');

    expect(validateResponse.ok).toBe(false);
    expect(validateResponse.status).toBe(401);
  });
});

// Additional integration tests for auth context
describe('Auth Context Integration', () => {
  beforeEach(() => {
    resetMockAPI();
    resetMockState();
  });

  afterEach(() => {
    resetMockAPI();
    resetMockState();
  });

  it('should update auth state after successful login', async () => {
    const user = createMockUser({ username: 'testuser' });
    const token = 'test_token_123';

    // Login through mock app
    mockState.login(user, token);
    mockAPIClient.setToken(token);

    // Verify state is updated
    expect(mockState.getAuthState().isAuthenticated).toBe(true);
    expect(mockState.getAuthState().user).toEqual(user);
    expect(mockState.getAuthState().token).toBe(token);
  });

  it('should clear auth state after logout', () => {
    // Setup logged in state
    const user = createMockUser();
    const token = 'test_token_123';

    mockState.login(user, token);
    mockAPIClient.setToken(token);

    // Logout
    mockApp.auth.logout();

    // Verify state is cleared
    expect(mockState.getAuthState().isAuthenticated).toBe(false);
    expect(mockState.getAuthState().user).toBeNull();
    expect(mockState.getAuthState().token).toBeNull();
  });

  it('should handle login errors gracefully', async () => {
    // Mock failed login
    const response = await mockAPIClient.post('/api/auth/login', {
      username: 'testuser',
      password: 'WrongPassword123'
    });

    expect(response.ok).toBe(false);

    // Verify error state is set
    expect(mockState.getAuthState().error).toContain('Invalid credentials');
    expect(mockState.getAuthState().isAuthenticated).toBe(false);
  });
});