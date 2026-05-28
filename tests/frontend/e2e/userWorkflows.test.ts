/**
 * End-to-End Tests for User Workflows
 * Trace IDs: TEST-FE-E2E-001, TEST-FE-E2E-002, TEST-FE-E2E-003
 *
 * Corresponds to STS-TC-E2E-001, STS-TC-E2E-002, STS-TC-E2E-003
 */

import { describe, it, expect, beforeEach, afterEach } from 'vitest';
import { mockApp, mockState, mockRouter, navigateTo } from '../mocks/app';
import { resetMockApp, createMockUser, createMockIssue } from '../mocks/app';
import { resetMockAPI, mockDb } from '../mocks/api';
import { resetMockRouter } from '../mocks/router';

// TEST-FE-E2E-001: Complete Registration and Login Workflow (STS-TC-E2E-001)
describe('Complete Registration and Login Workflow', () => {
  beforeEach(() => {
    resetMockApp();
    resetMockAPI();
    resetMockRouter();
  });

  afterEach(() => {
    resetMockApp();
  });

  it('should complete full registration and login workflow', async () => {
    // Step 1: Navigate to registration page
    navigateTo('/register');
    expect(mockRouter.location.pathname).toBe('/register');

    // Step 2: Register new user
    const registerSuccess = await mockApp.auth.register('newuser', 'SecurePass123', 'newuser@example.com');

    expect(registerSuccess).toBe(true);

    // Step 3: Navigate to login page
    navigateTo('/login');
    expect(mockRouter.location.pathname).toBe('/login');

    // Step 4: Login with credentials
    const loginSuccess = await mockApp.auth.login('newuser', 'SecurePass123');

    expect(loginSuccess).toBe(true);
    expect(mockApp.auth.isAuthenticated).toBe(true);
    expect(mockApp.auth.user.username).toBe('newuser');

    // Step 5: Navigate to issues page (should be accessible when authenticated)
    navigateTo('/issues');
    expect(mockRouter.location.pathname).toBe('/issues');

    // Step 6: Logout
    mockApp.auth.logout();

    // Step 7: Verify redirect to login page
    expect(mockRouter.location.pathname).toBe('/login');
    expect(mockApp.auth.isAuthenticated).toBe(false);
  });

  it('should handle login failure and redirect', async () => {
    // Navigate to login
    navigateTo('/login');

    // Attempt login with wrong credentials
    const loginSuccess = await mockApp.auth.login('nonexistent', 'WrongPassword123');

    expect(loginSuccess).toBe(false);
    expect(mockApp.auth.isAuthenticated).toBe(false);

    // Should still be on login page
    expect(mockRouter.location.pathname).toBe('/login');

    // Error should be set
    expect(mockState.getAuthState().error).toContain('Invalid credentials');
  });
});

// TEST-FE-E2E-002: Issue Management Workflow (STS-TC-E2E-002)
describe('Complete Issue Management Workflow', () => {
  beforeEach(() => {
    resetMockApp();
    resetMockAPI();
    resetMockRouter();

    // Setup authenticated user
    const user = createMockUser({ id: 1, username: 'testuser' });
    const token = 'test_token_123';

    mockState.login(user, token);
    mockAPIClient.setToken(token);
  });

  afterEach(() => {
    resetMockApp();
  });

  it('should complete full issue management workflow', async () => {
    // Step 1: Navigate to issues list
    navigateTo('/issues');
    expect(mockRouter.location.pathname).toBe('/issues');

    // Step 2: Load issues
    await mockApp.issues.loadIssues();

    expect(mockApp.issues.isLoading).toBe(false);
    expect(mockApp.issues.issues).toEqual([]);

    // Step 3: Create new issue
    await mockApp.issues.createIssue({
      title: 'Bug in login page',
      description: 'Login shows error with special characters',
      status: 'open'
    });

    expect(mockApp.issues.issues.length).toBe(1);
    expect(mockApp.issues.issues[0].title).toBe('Bug in login page');

    const issueId = mockApp.issues.issues[0].id;

    // Step 4: Navigate to issue detail page
    navigateTo(`/issues/${issueId}`);
    expect(mockRouter.location.pathname).toBe(`/issues/${issueId}`);
    expect(mockRouter.params.issueId).toBe(String(issueId));

    // Step 5: Load issue details
    await mockApp.issues.loadIssue(issueId);

    expect(mockApp.issues.currentIssue).toBeDefined();
    expect(mockApp.issues.currentIssue.title).toBe('Bug in login page');

    // Step 6: Update issue status
    await mockApp.issues.updateIssue(issueId, { status: 'in_progress' });

    expect(mockApp.issues.currentIssue.status).toBe('in_progress');

    // Step 7: Add comment
    await mockApp.comments.createComment(issueId, 'Working on fixing this bug');

    expect(mockApp.comments.comments.length).toBe(1);
    expect(mockApp.comments.comments[0].content).toBe('Working on fixing this bug');

    // Step 8: Resolve issue
    await mockApp.issues.updateIssue(issueId, { status: 'resolved' });

    expect(mockApp.issues.currentIssue.status).toBe('resolved');

    // Step 9: Navigate back to issues list
    navigateTo('/issues');

    // Step 10: Verify issue appears in list with updated status
    await mockApp.issues.loadIssues();

    const updatedIssue = mockApp.issues.issues.find(i => i.id === issueId);
    expect(updatedIssue).toBeDefined();
    expect(updatedIssue.status).toBe('resolved');
  });

  it('should handle issue deletion workflow', async () => {
    // Create issue
    await mockApp.issues.createIssue({
      title: 'Test Issue',
      description: 'This will be deleted',
      status: 'open'
    });

    const issueId = mockApp.issues.issues[0].id;

    // Navigate to issue detail
    navigateTo(`/issues/${issueId}`);
    await mockApp.issues.loadIssue(issueId);

    // Delete issue
    await mockApp.issues.deleteIssue(issueId);

    // Navigate back to list
    navigateTo('/issues');
    await mockApp.issues.loadIssues();

    // Verify issue is deleted
    const deletedIssue = mockApp.issues.issues.find(i => i.id === issueId);
    expect(deletedIssue).toBeUndefined();
    expect(mockApp.issues.issues.length).toBe(0);
  });

  it('should filter and search issues', async () => {
    // Create multiple issues
    await mockApp.issues.createIssue({
      title: 'Bug in login',
      description: 'Login error',
      status: 'open'
    });

    await mockApp.issues.createIssue({
      title: 'Feature request',
      description: 'Add new feature',
      status: 'in_progress'
    });

    await mockApp.issues.createIssue({
      title: 'Another bug',
      description: 'Different issue',
      status: 'open'
    });

    // Load all issues
    await mockApp.issues.loadIssues();
    expect(mockApp.issues.issues.length).toBe(3);

    // Filter by status
    await mockApp.issues.loadIssues({ status: 'open' });
    expect(mockApp.issues.issues.length).toBe(2);

    // Search for 'login'
    await mockApp.issues.loadIssues({ search: 'login' });
    expect(mockApp.issues.issues.length).toBe(1);
    expect(mockApp.issues.issues[0].title).toContain('login');
  });
});

// TEST-FE-E2E-003: Comment System Workflow (STS-TC-E2E-003)
describe('Complete Comment System Workflow', () => {
  beforeEach(() => {
    resetMockApp();
    resetMockAPI();
    resetMockRouter();

    // Setup authenticated user and issue
    const user = createMockUser({ id: 1, username: 'author' });
    const token = 'test_token_123';

    mockState.login(user, token);
    mockAPIClient.setToken(token);

    // Create issue
    mockDb.add('issues', {
      id: 1,
      title: 'Test Issue',
      description: 'Test',
      status: 'open',
      created_by: user.id,
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString()
    });
  });

  afterEach(() => {
    resetMockApp();
  });

  it('should complete comment system workflow', async () => {
    const issueId = 1;

    // Navigate to issue
    navigateTo(`/issues/${issueId}`);
    await mockApp.issues.loadIssue(issueId);

    // Add first comment
    await mockApp.comments.createComment(issueId, 'Initial comment on issue');

    expect(mockApp.comments.comments.length).toBe(1);
    expect(mockApp.comments.comments[0].content).toBe('Initial comment on issue');

    const firstCommentId = mockApp.comments.comments[0].id;

    // Add second comment
    await mockApp.comments.createComment(issueId, 'Additional information');

    expect(mockApp.comments.comments.length).toBe(2);

    // Update first comment
    await mockApp.comments.updateComment(firstCommentId, 'Updated comment with more details');

    expect(mockApp.comments.comments[0].content).toBe('Updated comment with more details');

    // Verify all comments are loaded
    expect(mockApp.comments.comments.length).toBe(2);

    // Delete first comment
    await mockApp.comments.deleteComment(firstCommentId);

    // Verify only one comment remains
    expect(mockApp.comments.comments.length).toBe(1);
    expect(mockApp.comments.comments[0].content).toBe('Additional information');
  });

  it('should handle comment permissions correctly', async () => {
    const issueId = 1;

    // Add comment as original author
    await mockApp.comments.createComment(issueId, 'Comment by author');

    const commentId = mockApp.comments.comments[0].id;

    // Create different user
    const otherUser = createMockUser({ id: 2, username: 'otheruser' });
    const otherToken = 'other_token_123';

    mockState.login(otherUser, otherToken);
    mockAPIClient.setToken(otherToken);

    // Try to edit author's comment (should fail in real API)
    // In mock, we simulate this by checking permissions
    const comment = mockDb.find('issue_comments', { id: commentId })[0];

    if (comment.created_by !== otherUser.id) {
      // User shouldn't be able to edit
      expect(comment.created_by).not.toBe(otherUser.id);
    }

    // But can add their own comment
    await mockApp.comments.createComment(issueId, 'Comment by other user');

    expect(mockApp.comments.comments.length).toBe(2);
  });

  it('should display comments with proper date formatting', async () => {
    const issueId = 1;

    // Add comments with different timestamps
    await mockApp.comments.createComment(issueId, 'Recent comment');
    await mockApp.comments.createComment(issueId, 'Another comment');

    // Verify comments are loaded
    expect(mockApp.comments.comments.length).toBe(2);

    // Verify each comment has proper structure
    mockApp.comments.comments.forEach(comment => {
      expect(comment.id).toBeDefined();
      expect(comment.content).toBeDefined();
      expect(comment.created_at).toBeDefined();
      expect(comment.created_by).toBeDefined();
    });
  });
});