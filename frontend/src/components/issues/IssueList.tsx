/**
 * Issue List Component
 * Trace IDs: CL-FE-ISSUE-001, CAS-DC-001
 */

import React, { useEffect } from 'react';
import { useIssues } from '../hooks';
import { Link } from 'react-router-dom';
import type { IssueStatus, IssuePriority } from '../types';

/**
 * Issue list component displaying all issues with filters
 * Trace ID: CL-FE-ISSUE-001
 * CIS: DC-UI-001, DC-UI-003
 */
export const IssueList: React.FC = () => {
  const { issues, filters, setFilters, loadIssues, loading, error } = useIssues();

  useEffect(() => {
    loadIssues();
  }, [loadIssues, filters]);

  const handleStatusFilter = (status: string) => {
    setFilters({
      ...filters,
      status: status === 'all' ? undefined : status as IssueStatus,
    });
  };

  const handleSearchChange = (search: string) => {
    setFilters({
      ...filters,
      search: search || undefined,
    });
  };

  const getStatusColor = (status: IssueStatus): string => {
    const colors = {
      'Open': 'bg-green-100 text-green-800',
      'In Progress': 'bg-blue-100 text-blue-800',
      'Resolved': 'bg-yellow-100 text-yellow-800',
      'Closed': 'bg-gray-100 text-gray-800',
    };
    return colors[status];
  };

  const getPriorityColor = (priority: IssuePriority): string => {
    const colors = {
      'Low': 'bg-gray-100 text-gray-800',
      'Medium': 'bg-yellow-100 text-yellow-800',
      'High': 'bg-orange-100 text-orange-800',
      'Critical': 'bg-red-100 text-red-800',
    };
    return colors[priority];
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center mb-6">
          <h1 className="text-3xl font-bold text-gray-900">Issues</h1>
          <Link
            to="/issues/new"
            className="px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700"
          >
            Create Issue
          </Link>
        </div>

        {/* Filters */}
        <div className="bg-white shadow rounded-lg p-4 mb-6">
          <div className="flex flex-col sm:flex-row gap-4">
            <div className="flex-1">
              <input
                type="text"
                placeholder="Search issues..."
                className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
                onChange={(e) => handleSearchChange(e.target.value)}
              />
            </div>
            <div className="flex gap-2">
              {['all', 'Open', 'In Progress', 'Resolved', 'Closed'].map((status) => (
                <button
                  key={status}
                  onClick={() => handleStatusFilter(status)}
                  className={`px-4 py-2 rounded-md text-sm font-medium ${
                    filters.status === (status === 'all' ? undefined : status)
                      ? 'bg-indigo-600 text-white'
                      : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                  }`}
                >
                  {status}
                </button>
              ))}
            </div>
          </div>
        </div>

        {/* Error */}
        {error && (
          <div className="bg-red-50 border border-red-400 text-red-700 px-4 py-3 rounded mb-6">
            {error}
          </div>
        )}

        {/* Loading */}
        {loading ? (
          <div className="flex justify-center items-center h-64">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
          </div>
        ) : (
          /* Issue List */
          <div className="bg-white shadow rounded-lg overflow-hidden">
            {issues.length === 0 ? (
              <div className="text-center py-12">
                <p className="text-gray-500">No issues found</p>
              </div>
            ) : (
              <ul className="divide-y divide-gray-200">
                {issues.map((issue) => (
                  <li key={issue.id} className="px-6 py-4 hover:bg-gray-50">
                    <Link to={`/issues/${issue.id}`} className="block">
                      <div className="flex items-center justify-between">
                        <div className="flex-1">
                          <h3 className="text-lg font-medium text-indigo-600 hover:text-indigo-900">
                            {issue.title}
                          </h3>
                          <p className="mt-1 text-sm text-gray-600 line-clamp-2">
                            {issue.description || 'No description'}
                          </p>
                        </div>
                        <div className="ml-4 flex flex-col gap-2 items-end">
                          <span className={`px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(issue.status)}`}>
                            {issue.status}
                          </span>
                          <span className={`px-3 py-1 rounded-full text-xs font-medium ${getPriorityColor(issue.priority)}`}>
                            {issue.priority}
                          </span>
                        </div>
                      </div>
                    </Link>
                  </li>
                ))}
              </ul>
            )}
          </div>
        )}
      </div>
    </div>
  );
};
