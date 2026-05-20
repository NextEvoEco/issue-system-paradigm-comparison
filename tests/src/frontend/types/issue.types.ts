/**
 * Issue Types
 *
 * Trace ID: CODE-FE-TYPES-ISSUE-001
 * SDS Trace: SDS-INT-FE-001
 * CAS Trace: CAS-INT-003
 */

/**
 * Issue status values
 * Trace: DC-ISSUE-001
 */
export type IssueStatus = 'Open' | 'In Progress' | 'Done';

/**
 * Issue priority values
 * Trace: DC-ISSUE-002
 */
export type IssuePriority = 'Low' | 'Medium' | 'High';

/**
 * Issue entity type
 * Trace: DATA-ISSUE-001
 */
export interface Issue {
  id: number;
  title: string;
  description: string | null;
  status: IssueStatus;
  priority: IssuePriority;
  assignee_id: number | null;
  reporter_id: number;
  created_at: string;
  updated_at: string;
}

/**
 * Issue creation payload
 */
export interface IssueCreate {
  title: string;
  description?: string;
  status?: IssueStatus;
  priority?: IssuePriority;
  assignee_id?: number | null;
}

/**
 * Issue update payload
 */
export interface IssueUpdate {
  title?: string;
  description?: string | null;
  status?: IssueStatus;
  priority?: IssuePriority;
  assignee_id?: number | null;
}

/**
 * Issue list query parameters
 */
export interface IssueFilters {
  status?: IssueStatus | '';
  search?: string;
}

/**
 * Issue list response
 */
export interface IssueListResponse {
  issues: Issue[];
  total: number;
}

/**
 * Issue state
 * Trace: DC-STATE-001
 */
export interface IssueState {
  issues: Issue[];
  selectedIssue: Issue | null;
  loading: boolean;
  error: string | null;
  filters: IssueFilters;
}

/**
 * Issue action types
 */
export type IssueAction =
  | { type: 'ISSUE_SET_ISSUES'; payload: Issue[] }
  | { type: 'ISSUE_SET_SELECTED'; payload: Issue | null }
  | { type: 'ISSUE_SET_LOADING'; payload: boolean }
  | { type: 'ISSUE_SET_ERROR'; payload: string | null }
  | { type: 'ISSUE_SET_FILTERS'; payload: Partial<IssueFilters> }
  | { type: 'ISSUE_ADD_ISSUE'; payload: Issue }
  | { type: 'ISSUE_UPDATE_ISSUE'; payload: { id: number; data: Partial<Issue> } }
  | { type: 'ISSUE_REMOVE_ISSUE'; payload: number };
