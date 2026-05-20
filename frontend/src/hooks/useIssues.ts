/**
 * Issue Management Hook
 * Trace IDs: FN-FE-ISSUE-001, FN-FE-ISSUE-002
 */

import { useState, useCallback } from 'react';
import { issueService } from '../services';
import type { Issue, IssueFilters, IssueCreateRequest, IssueUpdateRequest } from '../types';

/**
 * Custom hook for issue management
 * Trace ID: FN-FE-ISSUE-001, FN-FE-ISSUE-002
 * CIS: DC-DATA-001, DC-UI-001
 */
export const useIssues = () => {
  const [issues, setIssues] = useState<Issue[]>([]);
  const [currentIssue, setCurrentIssue] = useState<Issue | null>(null);
  const [filters, setFilters] = useState<IssueFilters>({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  /**
   * Load all issues with filters
   * Trace ID: FN-FE-ISSUE-001
   * CIS: DC-DATA-002
   */
  const loadIssues = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await issueService.getIssues(filters);
      setIssues(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load issues');
    } finally {
      setLoading(false);
    }
  }, [filters]);

  /**
   * Load single issue by ID
   * Trace ID: FN-FE-ISSUE-001
   */
  const loadIssue = useCallback(async (id: number) => {
    setLoading(true);
    setError(null);
    try {
      const data = await issueService.getIssue(id);
      setCurrentIssue(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load issue');
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * Create new issue
   * Trace ID: FN-FE-ISSUE-002
   * CIS: DC-DATA-003
   */
  const createIssue = useCallback(async (data: IssueCreateRequest) => {
    setLoading(true);
    setError(null);
    try {
      const newIssue = await issueService.createIssue(data);
      setIssues(prev => [...prev, newIssue]);
      return newIssue;
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to create issue';
      setError(errorMessage);
      throw new Error(errorMessage);
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * Update existing issue
   * Trace ID: FN-FE-ISSUE-002
   * CIS: DC-DATA-003
   */
  const updateIssue = useCallback(async (id: number, data: IssueUpdateRequest) => {
    setLoading(true);
    setError(null);
    try {
      const updatedIssue = await issueService.updateIssue(id, data);
      setIssues(prev =>
        prev.map(issue => (issue.id === id ? updatedIssue : issue))
      );
      if (currentIssue?.id === id) {
        setCurrentIssue(updatedIssue);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update issue');
      throw err;
    } finally {
      setLoading(false);
    }
  }, [currentIssue]);

  /**
   * Delete issue
   * Trace ID: FN-FE-ISSUE-002
   * CIS: DC-DATA-002
   */
  const deleteIssue = useCallback(async (id: number) => {
    setLoading(true);
    setError(null);
    try {
      await issueService.deleteIssue(id);
      setIssues(prev => prev.filter(issue => issue.id !== id));
      if (currentIssue?.id === id) {
        setCurrentIssue(null);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete issue');
      throw err;
    } finally {
      setLoading(false);
    }
  }, [currentIssue]);

  return {
    issues,
    currentIssue,
    filters,
    setFilters,
    loadIssues,
    loadIssue,
    createIssue,
    updateIssue,
    deleteIssue,
    loading,
    error,
  };
};
