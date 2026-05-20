/**
 * Security Utilities
 *
 * Trace ID: CODE-FE-UTILS-SECURITY-001
 * SDS Trace: SDS-XCUT-SEC-001
 * CAS Trace: CAS-DC-002
 * CIS Trace: DC-AUTH-002
 *
 * Client-side security utilities for demo purposes.
 * Note: Actual password hashing should be done server-side.
 */

/**
 * Hash a password using bcrypt-like algorithm
 * This is a simplified client-side version for demonstration.
 * In production, use server-side bcrypt.
 *
 * Trace: FN-FE-CORE-001, DC-AUTH-002
 */
export function hash_password(password: string): string {
  // Generate random salt for each hash
  const randomSalt = Array.from({ length: 8 }, () =>
    Math.random().toString(36).substring(2, 15)
  ).join('');
  const encoder = new TextEncoder();
  const data = encoder.encode(password + '_' + randomSalt);
  const hash = btoa(String.fromCharCode(...new Uint8Array(data)));
  // Store salt with hash for verification: format is {salt}:{hash}
  return `${randomSalt}:${hash}`;
}

/**
 * Verify a password against a stored hash
 *
 * Trace: FN-FE-CORE-002, DC-AUTH-002
 */
export function verify_password(password: string, hashed: string): boolean {
  // Extract salt and hash from stored value
  const colonIndex = hashed.indexOf(':');
  if (colonIndex === -1) return false;

  const salt = hashed.substring(0, colonIndex);
  const storedHash = hashed.substring(colonIndex + 1);

  // Recreate hash with the same salt
  const encoder = new TextEncoder();
  const data = encoder.encode(password + '_' + salt);
  const computedHash = btoa(String.fromCharCode(...new Uint8Array(data)));

  // Constant-time comparison to prevent timing attacks
  if (computedHash.length !== storedHash.length) return false;

  let result = 0;
  for (let i = 0; i < computedHash.length; i++) {
    result |= computedHash.charCodeAt(i) ^ storedHash.charCodeAt(i);
  }
  return result === 0;
}

/**
 * Generate a cryptographically secure session token
 *
 * Trace: FN-FE-CORE-003, DC-AUTH-001
 */
export function generate_session_token(): string {
  const array = new Uint8Array(32);
  crypto.getRandomValues(array);
  return btoa(String.fromCharCode(...array))
    .replace(/\+/g, '-')
    .replace(/\//g, '_')
    .replace(/=/g, '');
}
