/**
 * Issue Hook
 *
 * Trace ID: CODE-FE-HOOK-ISSUE-001
 * SDS Trace: SDS-DES-FE-003
 * CAS Trace: CAS-AC-005, CAS-DC-005
 * CIS Trace: DC-STATE-001
 */

import { useContext } from 'react';
import { IssueContext } from '../store/issueSlice';
import type { IssueContextValue } from '../store/issueSlice';

/**
 * Hook to access issue state and actions
 * Trace: FN-FE-HOOK-002
 */
export function useIssues(): IssueContextValue {
  const context = useContext(IssueContext);

  if (!context) {
    throw new Error('useIssues must be used within an IssueProvider');
  }

  return context;
}
