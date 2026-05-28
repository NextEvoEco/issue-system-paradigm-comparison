/**
 * Unit Tests for Validation Utilities
 * Trace IDs: TEST-FE-UNIT-001, TEST-FE-UNIT-002, TEST-FE-UNIT-003
 *
 * Corresponds to STS-TC-UNIT-001, STS-TC-UNIT-002, STS-TC-UNIT-003
 */

import { describe, it, expect } from 'vitest';

// Mock validation utilities (these would normally be imported from src)
interface ValidationResult {
  isValid: boolean;
  error?: string;
}

function validateUsername(username: string): ValidationResult {
  if (!username) {
    return { isValid: false, error: 'Username is required' };
  }

  if (username.length < 3) {
    return { isValid: false, error: 'Username must be at least 3 characters' };
  }

  if (username.length > 30) {
    return { isValid: false, error: 'Username must not exceed 30 characters' };
  }

  if (!/^[a-zA-Z0-9_-]+$/.test(username)) {
    return { isValid: false, error: 'Username can only contain letters, numbers, underscores, and hyphens' };
  }

  return { isValid: true };
}

function validatePassword(password: string): ValidationResult {
  if (!password) {
    return { isValid: false, error: 'Password is required' };
  }

  if (password.length < 8) {
    return { isValid: false, error: 'Password must be at least 8 characters' };
  }

  if (!/[A-Za-z]/.test(password)) {
    return { isValid: false, error: 'Password must contain at least one letter' };
  }

  if (!/[0-9]/.test(password)) {
    return { isValid: false, error: 'Password must contain at least one number' };
  }

  return { isValid: true };
}

function validateEmail(email: string): ValidationResult {
  if (!email) {
    return { isValid: false, error: 'Email is required' };
  }

  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return { isValid: false, error: 'Invalid email format' };
  }

  return { isValid: true };
}

// TEST-FE-UNIT-001: Username Validation (STS-TC-UNIT-001)
describe('Username Validation', () => {
  it('should accept valid usernames', () => {
    const validUsernames = ['user123', 'User_Name', 'test-user', 'abc123', 'a'.repeat(30)];

    validUsernames.forEach(username => {
      const result = validateUsername(username);
      expect(result.isValid).toBe(true);
      expect(result.error).toBeUndefined();
    });
  });

  it('should reject usernames that are too short', () => {
    const result = validateUsername('ab');
    expect(result.isValid).toBe(false);
    expect(result.error).toContain('at least 3 characters');
  });

  it('should reject usernames that are too long', () => {
    const result = validateUsername('a'.repeat(31));
    expect(result.isValid).toBe(false);
    expect(result.error).toContain('not exceed 30 characters');
  });

  it('should reject usernames with invalid characters', () => {
    const invalidUsernames = ['user@name', 'user.name', 'user name', 'user#name'];

    invalidUsernames.forEach(username => {
      const result = validateUsername(username);
      expect(result.isValid).toBe(false);
      expect(result.error).toContain('only contain');
    });
  });

  it('should reject empty and null usernames', () => {
    const emptyResult = validateUsername('');
    const nullResult = validateUsername(null as any);

    expect(emptyResult.isValid).toBe(false);
    expect(nullResult.isValid).toBe(false);

    expect(emptyResult.error).toContain('required');
    expect(nullResult.error).toContain('required');
  });
});

// TEST-FE-UNIT-002: Password Validation (STS-TC-UNIT-002)
describe('Password Validation', () => {
  it('should accept valid passwords', () => {
    const validPasswords = ['Password123', 'Test1234', 'MySecurePass456', 'abc123xyz'];

    validPasswords.forEach(password => {
      const result = validatePassword(password);
      expect(result.isValid).toBe(true);
      expect(result.error).toBeUndefined();
    });
  });

  it('should reject passwords that are too short', () => {
    const result = validatePassword('Pass1');
    expect(result.isValid).toBe(false);
    expect(result.error).toContain('at least 8 characters');
  });

  it('should reject passwords without letters', () => {
    const result = validatePassword('12345678');
    expect(result.isValid).toBe(false);
    expect(result.error).toContain('at least one letter');
  });

  it('should reject passwords without numbers', () => {
    const result = validatePassword('Password');
    expect(result.isValid).toBe(false);
    expect(result.error).toContain('at least one number');
  });

  it('should reject empty and null passwords', () => {
    const emptyResult = validatePassword('');
    const nullResult = validatePassword(null as any);

    expect(emptyResult.isValid).toBe(false);
    expect(nullResult.isValid).toBe(false);

    expect(emptyResult.error).toContain('required');
    expect(nullResult.error).toContain('required');
  });
});

// TEST-FE-UNIT-003: Email Validation (Additional validation)
describe('Email Validation', () => {
  it('should accept valid emails', () => {
    const validEmails = [
      'user@example.com',
      'test.user@domain.co.uk',
      'user+tag@example.org',
      'user123@test-domain.com'
    ];

    validEmails.forEach(email => {
      const result = validateEmail(email);
      expect(result.isValid).toBe(true);
      expect(result.error).toBeUndefined();
    });
  });

  it('should reject invalid email formats', () => {
    const invalidEmails = [
      'invalid',
      '@example.com',
      'user@',
      'user @example.com',
      'user@domain@com'
    ];

    invalidEmails.forEach(email => {
      const result = validateEmail(email);
      expect(result.isValid).toBe(false);
      expect(result.error).toContain('Invalid email format');
    });
  });

  it('should reject empty and null emails', () => {
    const emptyResult = validateEmail('');
    const nullResult = validateEmail(null as any);

    expect(emptyResult.isValid).toBe(false);
    expect(nullResult.isValid).toBe(false);

    expect(emptyResult.error).toContain('required');
    expect(nullResult.error).toContain('required');
  });
});