/**
 * Issue Card Component
 *
 * Trace ID: CODE-FE-COMP-ISSUE-CARD-001
 * SDS Trace: SDS-DES-FE-002
 * CAS Trace: CAS-AC-004
 */

import { Link } from 'react-router-dom';
import type { Issue } from '../../types/issue.types';

/**
 * Status badge styles
 */
const statusStyles: Record<Issue['status'], string> = {
  'Open': 'bg-green-100 text-green-800',
  'In Progress': 'bg-yellow-100 text-yellow-800',
  'Done': 'bg-gray-100 text-gray-800'
};

/**
 * Priority badge styles
 */
const priorityStyles: Record<Issue['priority'], string> = {
  'Low': 'bg-blue-100 text-blue-800',
  'Medium': 'bg-purple-100 text-purple-800',
  'High': 'bg-red-100 text-red-800'
};

/**
 * Issue card props
 */
export interface IssueCardProps {
  issue: Issue;
}

/**
 * Issue card component for displaying a single issue in a list
 * Trace: CL-FE-ISSUE-002, TEST-E2E-007
 */
export function IssueCard({ issue }: IssueCardProps): React.JSX.Element {
  return (
    <Link
      to={`/issues/${issue.id}`}
      className="block bg-white border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow"
    >
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <h3 className="text-lg font-semibold text-gray-800">{issue.title}</h3>
          {issue.description && (
            <p className="text-gray-600 mt-1 line-clamp-2">{issue.description}</p>
          )}
        </div>
      </div>

      <div className="flex items-center gap-2 mt-3">
        <span className={`px-2 py-1 rounded text-xs font-medium ${statusStyles[issue.status]}`}>
          {issue.status}
        </span>
        <span className={`px-2 py-1 rounded text-xs font-medium ${priorityStyles[issue.priority]}`}>
          {issue.priority}
        </span>
      </div>

      <div className="text-sm text-gray-500 mt-2">
        Created: {new Date(issue.created_at).toLocaleDateString()}
      </div>
    </Link>
  );
}
