/**
 * Authentication Hook
 *
 * Trace ID: CODE-FE-HOOK-AUTH-001
 * SDS Trace: SDS-DES-FE-003
 * CAS Trace: CAS-AC-005, CAS-DC-005
 * CIS Trace: DC-STATE-002
 */

import { useContext } from 'react';
import { AuthContext } from '../store/authSlice';
import type { AuthContextValue } from '../store/authSlice';

/**
 * Hook to access authentication state and actions
 * Trace: FN-FE-HOOK-001
 */
export function useAuth(): AuthContextValue {
  const context = useContext(AuthContext);

  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }

  return context;
}
