/**
 * Issue Service
 * Trace IDs: FN-FE-ISSUE-001, FN-FE-ISSUE-002
 */

import apiClient from './api';
import type { Issue, IssueCreateRequest, IssueUpdateRequest, IssueFilters } from '../types';

/**
 * Issue service for CRUD operations and filtering
 * Trace ID: FN-FE-ISSUE-001, FN-FE-ISSUE-002
 * CIS: DC-DATA-001, DC-DATA-002, DC-API-001, DC-API-002
 */
class IssueService {
  /**
   * Get all issues with optional filters
   * Trace ID: FN-FE-ISSUE-001
   * CIS: DC-DATA-002
   */
  async getIssues(filters?: IssueFilters): Promise<Issue[]> {
    const params = new URLSearchParams();

    if (filters?.status) {
      params.append('status', filters.status);
    }

    if (filters?.search) {
      params.append('search', filters.search);
    }

    const endpoint = params.toString() ? `/api/issues?${params}` : '/api/issues';
    return apiClient.get<Issue[]>(endpoint);
  }

  /**
   * Get single issue by ID
   * Trace ID: FN-FE-ISSUE-001
   */
  async getIssue(id: number): Promise<Issue> {
    return apiClient.get<Issue>(`/api/issues/${id}`);
  }

  /**
   * Create new issue
   * Trace ID: FN-FE-ISSUE-002
   * CIS: DC-DATA-003
   */
  async createIssue(data: IssueCreateRequest): Promise<Issue> {
    return apiClient.post<Issue>('/api/issues', data);
  }

  /**
   * Update existing issue
   * Trace ID: FN-FE-ISSUE-002
   * CIS: DC-DATA-003
   */
  async updateIssue(id: number, data: IssueUpdateRequest): Promise<Issue> {
    return apiClient.put<Issue>(`/api/issues/${id}`, data);
  }

  /**
   * Delete issue
   * Trace ID: FN-FE-ISSUE-002
   * CIS: DC-DATA-002
   */
  async deleteIssue(id: number): Promise<void> {
    return apiClient.delete<void>(`/api/issues/${id}`);
  }
}

// Create singleton instance
export const issueService = new IssueService();

export default IssueService;
