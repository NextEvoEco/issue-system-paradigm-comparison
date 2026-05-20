/**
 * Issue Management Unit Tests
 *
 * Tests for issue-related functions and components.
 * Trace IDs: TEST-FE-UNIT-005 to TEST-FE-UNIT-009
 *
 * STS Traceability:
 * - STS-TC-UNIT-005: Issue Status Validation
 * - STS-TC-UNIT-006: Issue Priority Validation
 * - STS-TC-UNIT-007: Issue Title Validation
 * - STS-TC-UNIT-008: Issue Query Builder - Status Filter
 * - STS-TC-UNIT-009: Issue Query Builder - Search Filter
 */

import { describe, it, expect, beforeEach } from 'vitest';
import { resetMocks } from '../mocks/api';
import type { Issue } from '../mocks/api';

describe('Issue Management Unit Tests', () => {
  beforeEach(() => {
    resetMocks();
  });

  describe('TEST-FE-UNIT-005: Issue Status Validation', () => {
    it('should accept "Open" status', async () => {
      const { validate_issue_status } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_status('Open');

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should accept "In Progress" status', async () => {
      const { validate_issue_status } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_status('In Progress');

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should accept "Done" status', async () => {
      const { validate_issue_status } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_status('Done');

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should reject invalid status', async () => {
      const { validate_issue_status } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_status('Invalid');

      expect(result.isValid).toBe(false);
      expect(result.errors.length).toBeGreaterThan(0);
    });

    it('should default empty string to "Open"', async () => {
      const { validate_issue_status } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_status('');

      expect(result.value).toBe('Open');
    });

    it('should default null to "Open"', async () => {
      const { validate_issue_status } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_status(null);

      expect(result.value).toBe('Open');
    });
  });

  describe('TEST-FE-UNIT-006: Issue Priority Validation', () => {
    it('should accept "Low" priority', async () => {
      const { validate_issue_priority } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_priority('Low');

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should accept "Medium" priority', async () => {
      const { validate_issue_priority } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_priority('Medium');

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should accept "High" priority', async () => {
      const { validate_issue_priority } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_priority('High');

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should reject invalid priority', async () => {
      const { validate_issue_priority } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_priority('Invalid');

      expect(result.isValid).toBe(false);
      expect(result.errors.length).toBeGreaterThan(0);
    });

    it('should default null to "Medium"', async () => {
      const { validate_issue_priority } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_priority(null);

      expect(result.value).toBe('Medium');
    });
  });

  describe('TEST-FE-UNIT-007: Issue Title Validation', () => {
    it('should accept title with 1 character', async () => {
      const { validate_issue_title } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_title('A');

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should accept title with 200 characters', async () => {
      const { validate_issue_title } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_title('A'.repeat(200));

      expect(result.isValid).toBe(true);
      expect(result.errors).toHaveLength(0);
    });

    it('should reject title with 201 characters', async () => {
      const { validate_issue_title } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_title('A'.repeat(201));

      expect(result.isValid).toBe(false);
      expect(result.errors).toContain('Title must be at most 200 characters');
    });

    it('should reject whitespace-only title', async () => {
      const { validate_issue_title } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_title('   ');

      expect(result.isValid).toBe(false);
      expect(result.errors.length).toBeGreaterThan(0);
    });

    it('should reject empty title', async () => {
      const { validate_issue_title } = await import('../../src/frontend/utils/validation');

      const result = validate_issue_title('');

      expect(result.isValid).toBe(false);
      expect(result.errors).toContain('Title is required');
    });
  });

  describe('TEST-FE-UNIT-008: Issue Query Builder - Status Filter', () => {
    it('should apply status filter when provided', async () => {
      const { build_issue_query } = await import('../../src/frontend/utils/queries');

      const query = build_issue_query({ status: 'Open' });

      expect(query).toContain('status');
      expect(query).toContain('Open');
    });

    it('should apply "In Progress" status filter', async () => {
      const { build_issue_query } = await import('../../src/frontend/utils/queries');

      const query = build_issue_query({ status: 'In Progress' });

      expect(query).toContain('status');
      expect(query).toContain('In Progress');
    });

    it('should not include status filter when not provided', async () => {
      const { build_issue_query } = await import('../../src/frontend/utils/queries');

      const query = build_issue_query({});

      expect(query).not.toContain('status');
    });
  });

  describe('TEST-FE-UNIT-009: Issue Query Builder - Search Filter', () => {
    it('should apply search filter when provided', async () => {
      const { build_issue_query } = await import('../../src/frontend/utils/queries');

      const query = build_issue_query({ search: 'bug' });

      expect(query).toContain('search');
      expect(query).toContain('bug');
    });

    it('should handle search with partial string matching', async () => {
      const { build_issue_query } = await import('../../src/frontend/utils/queries');

      const query = build_issue_query({ search: 'fix' });

      expect(query).toContain('fix');
    });

    it('should not include search filter when not provided', async () => {
      const { build_issue_query } = await import('../../src/frontend/utils/queries');

      const query = build_issue_query({});

      expect(query).not.toContain('search');
    });
  });
});
