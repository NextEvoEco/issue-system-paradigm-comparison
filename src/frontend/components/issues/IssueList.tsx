/**
 * Issue List Component
 *
 * Trace ID: CODE-FE-COMP-ISSUE-LIST-001
 * SDS Trace: SDS-DES-FE-002
 * CAS Trace: CAS-AC-004
 */

import { useEffect } from 'react';
import { useIssueContext } from '../../store/issueSlice';
import { IssueCard } from './IssueCard';
import type { IssueFilters } from '../../types/issue.types';

/**
 * Issue list props
 */
export interface IssueListProps {
  filters?: IssueFilters;
}

/**
 * Issue list component
 * Trace: CL-FE-ISSUE-001, TEST-E2E-007
 */
export function IssueList({ filters }: IssueListProps): React.JSX.Element {
  const { state, fetchIssues, clearError } = useIssueContext();

  useEffect(() => {
    clearError();
    fetchIssues(filters);
  }, [filters?.status, filters?.search, fetchIssues, clearError]);

  if (state.loading) {
    return (
      <div className="flex justify-center items-center py-8">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  if (state.error) {
    return (
      <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded">
        {state.error}
      </div>
    );
  }

  if (state.issues.length === 0) {
    return (
      <div className="text-center py-8 text-gray-500">
        No issues found. Create one to get started!
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {state.issues.map((issue) => (
        <IssueCard key={issue.id} issue={issue} />
      ))}
    </div>
  );
}
