/**
 * Issue List Page
 *
 * Trace ID: CODE-FE-VIEW-ISSUE-LIST-001
 * SDS Trace: SDS-DES-FE-002, SDS-DES-FE-004
 * CAS Trace: CAS-AC-004
 */

import { useState, useEffect, useMemo } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuthContext } from '../store/authSlice';
import { useIssueContext } from '../store/issueSlice';
import { IssueList } from '../components/issues/IssueList';
import { Button } from '../components/common/Button';
import { Input } from '../components/common/Input';
import { Select } from '../components/common/Select';
import type { IssueStatus } from '../types/issue.types';

/**
 * Issue list page component
 * Trace: FL-FE-ISSUE-LIST-PAGE-001, TEST-E2E-007, TEST-E2E-008, TEST-E2E-009
 */
export function IssueListPage(): React.JSX.Element {
  const navigate = useNavigate();
  const { state: authState, logout } = useAuthContext();
  const { state: issueState, setFilters } = useIssueContext();

  const [statusFilter, setStatusFilter] = useState<IssueStatus | ''>('');
  const [searchQuery, setSearchQuery] = useState('');

  const statusOptions: Array<{ value: IssueStatus | ''; label: string }> = [
    { value: '', label: 'All Statuses' },
    { value: 'Open', label: 'Open' },
    { value: 'In Progress', label: 'In Progress' },
    { value: 'Done', label: 'Done' }
  ];

  useEffect(() => {
    if (!authState.isAuthenticated) {
      navigate('/login', { replace: true });
    }
  }, [authState.isAuthenticated, navigate]);

  useEffect(() => {
    setFilters({
      status: statusFilter,
      search: searchQuery
    });
  }, [statusFilter, searchQuery, setFilters]);

  // Memoize filters to prevent unnecessary re-renders
  const memoizedFilters = useMemo(() => ({
    status: statusFilter,
    search: searchQuery
  }), [statusFilter, searchQuery]);

  const handleLogout = async (): Promise<void> => {
    await logout();
    navigate('/login');
  };

  if (!authState.isAuthenticated) {
    return null;
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <h1 className="text-2xl font-bold text-gray-900">Issues</h1>
            <div className="flex items-center gap-4">
              <span className="text-gray-700">
                {authState.user?.username}
              </span>
              <Button variant="secondary" onClick={handleLogout}>
                Logout
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* Main content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Filters and create button */}
        <div className="bg-white rounded-lg shadow p-4 mb-6">
          <div className="flex flex-col sm:flex-row gap-4 items-end sm:items-center justify-between">
            <div className="flex flex-col sm:flex-row gap-4 flex-1">
              <Select
                id="status-filter"
                name="status"
                label="Filter by Status"
                value={statusFilter}
                onChange={(e) => setStatusFilter(e.target.value as IssueStatus | '')}
                options={statusOptions}
              />
              <Input
                id="search-input"
                label="Search"
                type="text"
                placeholder="Search by title..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
              />
            </div>
            <Button onClick={() => navigate('/issues/new')}>
              Create Issue
            </Button>
          </div>
        </div>

        {/* Issue list */}
        <IssueList filters={memoizedFilters} />
      </main>
    </div>
  );
}
