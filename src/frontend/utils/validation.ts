/**
 * Validation Utilities
 *
 * Trace ID: CODE-FE-UTILS-VALIDATION-001
 * SDS Trace: SDS-XCUT-VAL-001
 * CAS Trace: CAS-DC-004
 * CIS Trace: DC-ERROR-002
 */

import type { IssueStatus, IssuePriority } from '../types/issue.types';

/**
 * Validation result type
 */
export interface ValidationResult {
  isValid: boolean;
  value?: string | number | null;
  errors: string[];
}

/**
 * Validate username
 * Trace: STS-TC-UNIT-003, BR-AUTH-001
 */
export function validate_username(username: string): ValidationResult {
  const errors: string[] = [];
  let value = username;

  if (!username || username.trim() === '') {
    errors.push('Username is required');
  } else {
    if (username.length < 3) {
      errors.push('Username must be at least 3 characters');
    }
    if (username.length > 50) {
      errors.push('Username must be at most 50 characters');
    }
    if (!/^[a-zA-Z0-9_]+$/.test(username)) {
      errors.push('Username can only contain letters, numbers, and underscores');
    }
  }

  return {
    isValid: errors.length === 0,
    value: username || null,
    errors
  };
}

/**
 * Validate password
 * Trace: STS-TC-UNIT-004, BR-AUTH-002
 */
export function validate_password(password: string): ValidationResult {
  const errors: string[] = [];

  if (!password || password === '') {
    errors.push('Password is required');
  } else if (password.length < 8) {
    errors.push('Password must be at least 8 characters');
  }

  return {
    isValid: errors.length === 0,
    value: password || null,
    errors
  };
}

/**
 * Validate issue status
 * Trace: STS-TC-UNIT-005, DC-ISSUE-001, BR-ISSUE-001
 */
export function validate_issue_status(status: string | null): ValidationResult {
  const validStatuses: IssueStatus[] = ['Open', 'In Progress', 'Done'];
  const value = status || 'Open';

  if (!status || status === '') {
    return {
      isValid: true,
      value: 'Open',
      errors: []
    };
  }

  if (!validStatuses.includes(status as IssueStatus)) {
    return {
      isValid: false,
      value: 'Open',
      errors: [`Status must be one of: ${validStatuses.join(', ')}`]
    };
  }

  return {
    isValid: true,
    value: status,
    errors: []
  };
}

/**
 * Validate issue priority
 * Trace: STS-TC-UNIT-006, DC-ISSUE-002, BR-ISSUE-003
 */
export function validate_issue_priority(priority: string | null): ValidationResult {
  const validPriorities: IssuePriority[] = ['Low', 'Medium', 'High'];
  const value = priority || 'Medium';

  if (!priority || priority === '') {
    return {
      isValid: true,
      value: 'Medium',
      errors: []
    };
  }

  if (!validPriorities.includes(priority as IssuePriority)) {
    return {
      isValid: false,
      value: 'Medium',
      errors: [`Priority must be one of: ${validPriorities.join(', ')}`]
    };
  }

  return {
    isValid: true,
    value: priority,
    errors: []
  };
}

/**
 * Validate issue title
 * Trace: STS-TC-UNIT-007, BR-ISSUE-001
 */
export function validate_issue_title(title: string): ValidationResult {
  const errors: string[] = [];

  if (!title || title === '') {
    errors.push('Title is required');
  } else {
    const trimmed = title.trim();
    if (trimmed === '') {
      errors.push('Title cannot be empty');
    } else if (trimmed.length > 200) {
      errors.push('Title must be at most 200 characters');
    }
  }

  return {
    isValid: errors.length === 0,
    value: title || null,
    errors
  };
}
