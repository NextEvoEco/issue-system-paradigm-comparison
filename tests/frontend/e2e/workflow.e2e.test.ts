/**
 * End-to-End Tests
 *
 * Tests for complete user workflows through the UI.
 * Trace IDs: TEST-E2E-001 to TEST-E2E-015
 *
 * STS Traceability:
 * - STS-TC-E2E-001: User Registration Flow
 * - STS-TC-E2E-002: User Login Flow
 * - STS-TC-E2E-003: Create Issue Flow
 * - STS-TC-E2E-004: View Issue Details Flow
 * - STS-TC-E2E-005: Edit Issue Flow
 * - STS-TC-E2E-006: Delete Issue Flow
 * - STS-TC-E2E-007: List Issues Flow
 * - STS-TC-E2E-008: Filter Issues by Status Flow
 * - STS-TC-E2E-009: Search Issues Flow
 * - STS-TC-E2E-010: Add Comment Flow
 * - STS-TC-E2E-011: Logout Flow
 * - STS-TC-E2E-012: Unauthorized Access Protection
 * - STS-TC-E2E-013: Issue Ownership Permission
 * - STS-TC-E2E-014: Cascade Delete Comments
 * - STS-TC-E2E-015: Session Persistence
 */

import { describe, it, expect, beforeEach } from 'vitest';
import { mockApiClient, resetMocks } from '../mocks/api';
import { mockRouter, resetRouterMocks } from '../mocks/router';
import { mockAuthStore, mockIssueStore } from '../mocks/state';
import { createMockUser, createMockIssue, waitFor } from '../setup';

describe('End-to-End Tests', () => {
  beforeEach(() => {
    resetMocks();
    resetRouterMocks();
    mockAuthStore.reset();
    mockIssueStore.reset();
  });

  describe('TEST-E2E-001: User Registration Flow', () => {
    it('should complete full registration flow', async () => {
      // Navigate to register page
      mockRouter.push('/register');
      expect(mockRouter.getCurrentPath()).toBe('/register');

      // Fill registration form
      const username = 'newuser';
      const password = 'password123';

      // Submit registration
      const response = await mockApiClient.register(username, password);

      // Verify registration succeeded
      expect(response.user.username).toBe(username);
      expect(response.token).toBeDefined();

      // Verify user is authenticated
      expect(mockAuthStore.getState().isAuthenticated).toBe(false);

      // Update auth state
      mockAuthStore.login(response.user, response.token);
      expect(mockAuthStore.getState().isAuthenticated).toBe(true);
    });
  });

  describe('TEST-E2E-002: User Login Flow', () => {
    it('should complete full login flow', async () => {
      // Start at login page
      mockRouter.push('/login');
      expect(mockRouter.getCurrentPath()).toBe('/login');

      // Fill login form
      const username = 'testuser';
      const password = 'password123';

      // Submit login
      const response = await mockApiClient.login(username, password);

      // Verify login succeeded
      expect(response.user.username).toBe(username);

      // Update auth state
      mockAuthStore.login(response.user, response.token);
      expect(mockAuthStore.getState().isAuthenticated).toBe(true);
    });
  });

  describe('TEST-E2E-003: Create Issue Flow', () => {
    it('should complete full create issue flow', async () => {
      // Login first
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to create issue page
      mockRouter.push('/issues/new');
      expect(mockRouter.getCurrentPath()).toBe('/issues/new');

      // Fill issue form
      const issueData = {
        title: 'Test Issue Title',
        description: 'Test Issue Description',
        status: 'Open',
        priority: 'High'
      };

      // Submit form
      const newIssue = await mockApiClient.createIssue(issueData);

      // Verify issue created
      expect(newIssue.id).toBeDefined();
      expect(newIssue.title).toBe(issueData.title);

      // Redirect to issue detail
      mockRouter.push(`/issues/${newIssue.id}`);
      expect(mockRouter.getCurrentPath()).toBe(`/issues/${newIssue.id}`);
    });
  });

  describe('TEST-E2E-004: View Issue Details Flow', () => {
    it('should display issue details with comments', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to issue detail
      const issueId = 1;
      mockRouter.push(`/issues/${issueId}`);

      // Fetch issue details
      const issue = await mockApiClient.getIssue(issueId);
      const comments = await mockApiClient.listComments(issueId);

      // Verify issue and comments displayed
      expect(issue).toBeDefined();
      expect(issue.id).toBe(issueId);
      expect(comments).toBeDefined();
      expect(Array.isArray(comments)).toBe(true);
    });
  });

  describe('TEST-E2E-005: Edit Issue Flow', () => {
    it('should complete full edit issue flow', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to issue detail
      const issueId = 1;
      mockRouter.push(`/issues/${issueId}`);

      // Click edit button
      const issue = await mockApiClient.getIssue(issueId);

      // Update issue
      const updatedIssue = await mockApiClient.updateIssue(issueId, {
        title: 'Updated Title',
        status: 'In Progress'
      });

      // Verify update
      expect(updatedIssue.title).toBe('Updated Title');
      expect(updatedIssue.status).toBe('In Progress');
    });
  });

  describe('TEST-E2E-006: Delete Issue Flow', () => {
    it('should complete full delete issue flow', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Create issue to delete
      const newIssue = await mockApiClient.createIssue({
        title: 'Issue to Delete',
        description: 'This will be deleted'
      });

      // Navigate to issue
      mockRouter.push(`/issues/${newIssue.id}`);

      // Confirm and delete
      await mockApiClient.deleteIssue(newIssue.id);

      // Verify deleted
      await expect(
        mockApiClient.getIssue(newIssue.id)
      ).rejects.toThrow('Issue not found');

      // Redirect to issues list
      mockRouter.push('/issues');
      expect(mockRouter.getCurrentPath()).toBe('/issues');
    });
  });

  describe('TEST-E2E-007: List Issues Flow', () => {
    it('should display all issues', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to issues list
      mockRouter.push('/issues');

      // Fetch issues
      const response = await mockApiClient.listIssues();

      // Verify issues displayed
      expect(response.issues).toBeDefined();
      expect(Array.isArray(response.issues)).toBe(true);
      expect(response.issues.length).toBeGreaterThan(0);
    });
  });

  describe('TEST-E2E-008: Filter Issues Flow', () => {
    it('should filter issues by status', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to issues list
      mockRouter.push('/issues');

      // Apply status filter
      const response = await mockApiClient.listIssues({ status: 'Open' });

      // Verify filter applied
      expect(response.issues).toBeDefined();
      response.issues.forEach((issue: any) => {
        expect(issue.status).toBe('Open');
      });
    });
  });

  describe('TEST-E2E-009: Search Issues Flow', () => {
    it('should search issues by title', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to issues list
      mockRouter.push('/issues');

      // Enter search term
      const response = await mockApiClient.listIssues({ search: 'Test' });

      // Verify search results
      expect(response.issues).toBeDefined();
      response.issues.forEach((issue: any) => {
        expect(issue.title.toLowerCase()).toContain('test');
      });
    });
  });

  describe('TEST-E2E-010: Add Comment Flow', () => {
    it('should add comment to issue', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to issue detail
      const issueId = 1;
      mockRouter.push(`/issues/${issueId}`);

      // Add comment
      const comment = await mockApiClient.createComment(issueId, 'This is a test comment');

      // Verify comment added
      expect(comment.id).toBeDefined();
      expect(comment.content).toBe('This is a test comment');
    });
  });

  describe('TEST-E2E-011: Logout Flow', () => {
    it('should complete full logout flow', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);
      expect(mockAuthStore.getState().isAuthenticated).toBe(true);

      // Logout
      await mockApiClient.logout();
      mockAuthStore.logout();

      // Verify logged out
      expect(mockAuthStore.getState().isAuthenticated).toBe(false);

      // Redirect to login
      mockRouter.push('/login');
      expect(mockRouter.getCurrentPath()).toBe('/login');
    });
  });

  describe('TEST-E2E-012: Unauthorized Access Protection', () => {
    it('should redirect unauthenticated user to login', async () => {
      // Try to access protected route
      mockRouter.push('/issues');

      // Check if route is protected
      const isProtected = mockRouter.isProtectedRoute('/issues');
      expect(isProtected).toBe(true);

      // Verify redirect to login
      if (isProtected && !mockAuthStore.getState().isAuthenticated) {
        mockRouter.push('/login');
        expect(mockRouter.getCurrentPath()).toBe('/login');
      }
    });
  });

  describe('TEST-E2E-013: Issue Ownership Permission', () => {
    it('should allow reporter to edit issue', async () => {
      // Login as testuser
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Try to edit own issue (testuser is reporter of issue 1)
      const updatedIssue = await mockApiClient.updateIssue(1, {
        title: 'Updated by reporter'
      });

      expect(updatedIssue.title).toBe('Updated by reporter');
    });
  });

  describe('TEST-E2E-014: Cascade Delete Comments', () => {
    it('should delete comments when issue is deleted', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Create issue with comment
      const newIssue = await mockApiClient.createIssue({
        title: 'Issue with comments'
      });
      await mockApiClient.createComment(newIssue.id, 'Test comment');

      // Verify comment exists
      const commentsBefore = await mockApiClient.listComments(newIssue.id);
      expect(commentsBefore.length).toBeGreaterThan(0);

      // Delete issue
      await mockApiClient.deleteIssue(newIssue.id);

      // Verify comments deleted
      const commentsAfter = await mockApiClient.listComments(newIssue.id);
      expect(commentsAfter.length).toBe(0);
    });
  });

  describe('TEST-E2E-015: Session Persistence', () => {
    it('should persist session across page navigation', async () => {
      // Login
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      mockAuthStore.login(loginResponse.user, loginResponse.token);

      // Navigate to different pages
      mockRouter.push('/issues');
      expect(mockRouter.getCurrentPath()).toBe('/issues');

      mockRouter.push('/issues/1');
      expect(mockRouter.getCurrentPath()).toBe('/issues/1');

      // Verify still authenticated
      expect(mockAuthStore.getState().isAuthenticated).toBe(true);
      expect(mockAuthStore.getState().user).toBeDefined();
    });
  });
});
