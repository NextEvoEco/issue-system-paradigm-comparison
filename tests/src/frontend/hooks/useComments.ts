/**
 * Comment Hook
 *
 * Trace ID: CODE-FE-HOOK-COMMENT-001
 * SDS Trace: SDS-DES-FE-003
 * CAS Trace: CAS-AC-005
 */

import { useContext } from 'react';
import { CommentContext } from '../store/commentSlice';
import type { CommentContextValue } from '../store/commentSlice';

/**
 * Hook to access comment state and actions
 * Trace: FN-FE-HOOK-003
 */
export function useComments(issueId: number): CommentContextValue {
  const context = useContext(CommentContext);

  if (!context) {
    throw new Error('useComments must be used within a CommentProvider');
  }

  return context;
}
