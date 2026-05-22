/**
 * Issue Detail Page
 *
 * Trace ID: CODE-FE-VIEW-ISSUE-DETAIL-001
 * SDS Trace: SDS-DES-FE-002, SDS-DES-FE-004
 * CAS Trace: CAS-AC-004
 */

import { useEffect } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { useAuthContext } from '../store/authSlice';
import { useIssueContext } from '../store/issueSlice';
import { IssueDetail } from '../components/issues/IssueDetail';

/**
 * Issue detail page component
 * Trace: FL-FE-ISSUE-DETAIL-PAGE-001, TEST-E2E-004
 */
export function IssueDetailPage(): React.JSX.Element | null {
  const navigate = useNavigate();
  const { id } = useParams<{ id: string }>();
  const { state: authState } = useAuthContext();
  const { state: issueState } = useIssueContext();
  const issue = issueState.selectedIssue;

  useEffect(() => {
    if (!authState.isAuthenticated) {
      navigate('/login', { replace: true });
    }
  }, [authState.isAuthenticated, navigate]);

  // Fetch issue data is handled by the IssueDetail component

  if (!authState.isAuthenticated) {
    return null;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <h1 className="text-2xl font-bold text-gray-900">
              {issue ? issue.title : 'Issue Details'}
            </h1>
            <div className="flex items-center gap-4">
              <span className="text-gray-700">
                {authState.user?.username}
              </span>
            </div>
          </div>
        </div>
      </header>

      {/* Main content */}
      <main className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <IssueDetail key={id} />
      </main>
    </div>
  );
}
