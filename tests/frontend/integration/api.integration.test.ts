/**
 * API Integration Tests
 *
 * Tests for frontend API integration with backend.
 * Trace IDs: TEST-FE-INT-001 to TEST-FE-INT-005
 *
 * STS Traceability:
 * - STS-TC-INT-001: User Registration API Integration
 * - STS-TC-INT-002: User Login API Integration
 * - STS-TC-INT-003: Session Management Integration
 * - STS-TC-INT-004: Issue CRUD API Integration
 * - STS-TC-INT-005: Comment API Integration
 */

import { describe, it, expect, beforeEach } from 'vitest';
import { mockApiClient, resetMocks } from '../mocks/api';
import { mockAuthStore } from '../mocks/state';
import { createMockUser } from '../setup';

describe('API Integration Tests', () => {
  beforeEach(() => {
    resetMocks();
  });

  describe('TEST-FE-INT-001: User Registration API Integration', () => {
    it('should register new user successfully', async () => {
      const response = await mockApiClient.register('newuser', 'password123');

      expect(response).toBeDefined();
      expect(response.user).toBeDefined();
      expect(response.user.username).toBe('newuser');
      expect(response.token).toBeDefined();
    });

    it('should reject duplicate username', async () => {
      await mockApiClient.register('testuser', 'password123');

      await expect(
        mockApiClient.register('testuser', 'password456')
      ).rejects.toThrow('Username already exists');
    });

    it('should return user object with id', async () => {
      const response = await mockApiClient.register('userid', 'password123');

      expect(response.user.id).toBeDefined();
      expect(typeof response.user.id).toBe('number');
    });
  });

  describe('TEST-FE-INT-002: User Login API Integration', () => {
    it('should login with valid credentials', async () => {
      const response = await mockApiClient.login('testuser', 'password123');

      expect(response).toBeDefined();
      expect(response.user.username).toBe('testuser');
      expect(response.token).toBeDefined();
    });

    it('should reject invalid username', async () => {
      await expect(
        mockApiClient.login('invaliduser', 'password123')
      ).rejects.toThrow('Invalid credentials');
    });

    it('should reject invalid password', async () => {
      await expect(
        mockApiClient.login('testuser', 'wrongpassword')
      ).rejects.toThrow('Invalid credentials');
    });
  });

  describe('TEST-FE-INT-003: Session Management Integration', () => {
    it('should get current user when authenticated', async () => {
      const loginResponse = await mockApiClient.login('testuser', 'password123');
      const currentUser = await mockApiClient.getCurrentUser();

      expect(currentUser).toBeDefined();
      expect(currentUser.username).toBe('testuser');
    });

    it('should reject request when not authenticated', async () => {
      await expect(
        mockApiClient.getCurrentUser()
      ).rejects.toThrow('Not authenticated');
    });

    it('should clear session on logout', async () => {
      await mockApiClient.login('testuser', 'password123');
      await mockApiClient.logout();

      await expect(
        mockApiClient.getCurrentUser()
      ).rejects.toThrow('Not authenticated');
    });
  });

  describe('TEST-FE-INT-004: Issue CRUD API Integration', () => {
    beforeEach(async () => {
      await mockApiClient.login('testuser', 'password123');
    });

    it('should list all issues', async () => {
      const response = await mockApiClient.listIssues();

      expect(response.issues).toBeDefined();
      expect(Array.isArray(response.issues)).toBe(true);
      expect(response.total).toBeDefined();
    });

    it('should filter issues by status', async () => {
      const response = await mockApiClient.listIssues({ status: 'Open' });

      expect(response.issues).toBeDefined();
      response.issues.forEach((issue: any) => {
        expect(issue.status).toBe('Open');
      });
    });

    it('should search issues by title', async () => {
      const response = await mockApiClient.listIssues({ search: 'Test' });

      expect(response.issues).toBeDefined();
      response.issues.forEach((issue: any) => {
        expect(issue.title.toLowerCase()).toContain('test');
      });
    });

    it('should create new issue', async () => {
      const newIssue = await mockApiClient.createIssue({
        title: 'New Test Issue',
        description: 'This is a new issue',
        status: 'Open',
        priority: 'Medium'
      });

      expect(newIssue.id).toBeDefined();
      expect(newIssue.title).toBe('New Test Issue');
    });

    it('should get issue by id', async () => {
      const issue = await mockApiClient.getIssue(1);

      expect(issue).toBeDefined();
      expect(issue.id).toBe(1);
    });

    it('should update existing issue', async () => {
      const updated = await mockApiClient.updateIssue(1, {
        title: 'Updated Title',
        status: 'In Progress'
      });

      expect(updated.title).toBe('Updated Title');
      expect(updated.status).toBe('In Progress');
    });

    it('should delete issue', async () => {
      await mockApiClient.deleteIssue(1);

      await expect(
        mockApiClient.getIssue(1)
      ).rejects.toThrow('Issue not found');
    });
  });

  describe('TEST-FE-INT-005: Comment API Integration', () => {
    beforeEach(async () => {
      await mockApiClient.login('testuser', 'password123');
    });

    it('should list comments for issue', async () => {
      const comments = await mockApiClient.listComments(1);

      expect(comments).toBeDefined();
      expect(Array.isArray(comments)).toBe(true);
    });

    it('should create new comment', async () => {
      const newComment = await mockApiClient.createComment(1, 'This is a test comment');

      expect(newComment.id).toBeDefined();
      expect(newComment.content).toBe('This is a test comment');
      expect(newComment.issue_id).toBe(1);
    });

    it('should associate comment with issue', async () => {
      const comment = await mockApiClient.createComment(2, 'Comment for issue 2');

      expect(comment.issue_id).toBe(2);
    });
  });
});
