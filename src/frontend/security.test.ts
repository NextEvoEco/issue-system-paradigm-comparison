import { describe, it, expect } from 'vitest';
import { hash_password, verify_password, generate_session_token } from './utils/security';

describe('Security Utilities', () => {
  describe('hash_password', () => {
    it('should hash password differently from plain text', () => {
      const password = 'password123';
      const hash = hash_password(password);

      expect(hash).toBeDefined();
      expect(hash).not.toBe(password);
      expect(hash.length).toBeGreaterThan(0);
    });

    it('should verify correct password', () => {
      const password = 'password123';
      const hash = hash_password(password);
      const isValid = verify_password(password, hash);

      expect(isValid).toBe(true);
    });

    it('should reject incorrect password', () => {
      const password = 'password123';
      const wrongPassword = 'wrongpassword';
      const hash = hash_password(password);
      const isValid = verify_password(wrongPassword, hash);

      expect(isValid).toBe(false);
    });

    it('should generate different hashes for same password (salt)', () => {
      const password = 'password123';
      const hash1 = hash_password(password);
      const hash2 = hash_password(password);

      expect(hash1).not.toBe(hash2);
    });
  });

  describe('generate_session_token', () => {
    it('should generate non-empty token', () => {
      const token = generate_session_token();

      expect(token).toBeDefined();
      expect(token.length).toBeGreaterThan(0);
      expect(typeof token).toBe('string');
    });

    it('should generate tokens with minimum length', () => {
      const token = generate_session_token();

      expect(token.length).toBeGreaterThanOrEqual(32);
    });

    it('should generate unique tokens', () => {
      const tokens = new Set();
      for (let i = 0; i < 100; i++) {
        tokens.add(generate_session_token());
      }

      expect(tokens.size).toBe(100);
    });

    it('should generate URL-safe tokens', () => {
      const token = generate_session_token();
      const urlSafeRegex = /^[a-zA-Z0-9_-]+$/;

      expect(urlSafeRegex.test(token)).toBe(true);
    });
  });
});
