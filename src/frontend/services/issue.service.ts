/**
 * Issue Service
 *
 * Trace ID: CODE-FE-SERVICE-ISSUE-001
 * SDS Trace: SDS-INT-FE-001
 * CAS Trace: CAS-INT-004
 */

import apiClient from './api';
import type { Issue, IssueCreate, IssueUpdate, IssueFilters, IssueListResponse } from '../types/issue.types';

/**
 * List issues with optional filters
 * Trace: TEST-FE-INT-004, API-ISSUE-001
 */
export async function listIssues(filters?: IssueFilters): Promise<IssueListResponse> {
  const params = new URLSearchParams();

  if (filters?.status && filters.status !== '') {
    params.append('status', filters.status);
  }
  if (filters?.search && filters.search !== '') {
    params.append('search', filters.search);
  }

  const queryString = params.toString();
  const url = queryString ? `/issues?${queryString}` : '/issues';

  const response = await apiClient.get<IssueListResponse>(url);
  return response.data;
}

/**
 * Get issue by ID
 * Trace: API-ISSUE-001
 */
export async function getIssue(id: number): Promise<Issue> {
  const response = await apiClient.get<Issue>(`/issues/${id}`);
  return response.data;
}

/**
 * Create a new issue
 * Trace: API-ISSUE-001
 */
export async function createIssue(data: IssueCreate): Promise<Issue> {
  const response = await apiClient.post<Issue>('/issues', data);
  return response.data;
}

/**
 * Update an existing issue
 * Trace: API-ISSUE-001
 */
export async function updateIssue(id: number, data: IssueUpdate): Promise<Issue> {
  const response = await apiClient.put<Issue>(`/issues/${id}`, data);
  return response.data;
}

/**
 * Delete an issue
 * Trace: API-ISSUE-001
 */
export async function deleteIssue(id: number): Promise<void> {
  await apiClient.delete(`/issues/${id}`);
}
