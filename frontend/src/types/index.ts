/**
 * Type Definitions
 * Trace IDs: FN-FE-TYPE-001, CAS-DC-001
 */

// User Types
export interface User {
  id: number;
  username: string;
  created_at: string;
  updated_at?: string;
}

export interface UserResponse {
  id: number;
  username: string;
  created_at: string;
  updated_at?: string;
}

// Auth Types
export interface LoginRequest {
  username: string;
  password: string;
}

export interface RegisterRequest {
  username: string;
  password: string;
}

export interface LoginResponse {
  token: string;
  user: User;
  expires_at: string;
}

export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
}

// Issue Types
export interface Issue {
  id: number;
  title: string;
  description: string | null;
  status: IssueStatus;
  priority: IssuePriority;
  reporter_id: number;
  assignee_id: number | null;
  created_at: string | null;
  updated_at: string | null;
}

export type IssueStatus = 'Open' | 'In Progress' | 'Resolved' | 'Closed';
export type IssuePriority = 'Low' | 'Medium' | 'High' | 'Critical';

export interface IssueCreateRequest {
  title: string;
  description?: string;
  status?: IssueStatus;
  priority?: IssuePriority;
  assignee_id?: number | null;
}

export interface IssueUpdateRequest {
  title?: string;
  description?: string;
  status?: IssueStatus;
  priority?: IssuePriority;
  assignee_id?: number | null;
}

// Comment Types
export interface Comment {
  id: number;
  text: string;
  issue_id: number;
  user_id: number;
  created_at: string | null;
}

export interface CommentCreateRequest {
  text: string;
}

// Filter Types
export interface IssueFilters {
  status?: IssueStatus;
  search?: string;
}

// API Response Types
export interface ApiResponse<T> {
  data: T;
  error?: string;
}

export interface ApiError {
  error: string;
  details?: unknown;
}

// Context Types
export interface AuthContextType {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (username: string, password: string) => Promise<void>;
  register: (username: string, password: string) => Promise<void>;
  logout: () => void;
  loading: boolean;
}

export interface IssueContextType {
  issues: Issue[];
  currentIssue: Issue | null;
  filters: IssueFilters;
  setFilters: (filters: IssueFilters) => void;
  loadIssues: () => Promise<void>;
  loadIssue: (id: number) => Promise<void>;
  createIssue: (data: IssueCreateRequest) => Promise<Issue>;
  updateIssue: (id: number, data: IssueUpdateRequest) => Promise<void>;
  deleteIssue: (id: number) => Promise<void>;
  loading: boolean;
}
