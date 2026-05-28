import request from './api'

// FN-FE-003: Issue API Functions
// Responsibility: Provide issue management API calls (CRUD operations) for issue data access

export interface Issue {
  id: number
  title: string
  description: string
  status: 'Open' | 'In Progress' | 'Done'
  priority: 'Low' | 'Medium' | 'High'
  assignee: string | null
  reporter: string
  created_at: string
  updated_at: string
}

export interface CreateIssueRequest {
  title: string
  description: string
  priority: 'Low' | 'Medium' | 'High'
}

export interface UpdateIssueRequest {
  title?: string
  description?: string
  status?: 'Open' | 'In Progress' | 'Done'
  priority?: 'Low' | 'Medium' | 'High'
  assignee?: string | null
}

export async function getIssues(): Promise<Issue[]> {
  return request<Issue[]>('/issues')
}

export async function getIssueById(id: number): Promise<Issue> {
  return request<Issue>(`/issues/${id}`)
}

export async function createIssue(data: CreateIssueRequest): Promise<Issue> {
  return request<Issue>('/issues', {
    method: 'POST',
    body: JSON.stringify(data),
  })
}

export async function updateIssue(id: number, data: UpdateIssueRequest): Promise<Issue> {
  return request<Issue>(`/issues/${id}`, {
    method: 'PUT',
    body: JSON.stringify(data),
  })
}

export async function deleteIssue(id: number): Promise<void> {
  return request<void>(`/issues/${id}`, {
    method: 'DELETE',
  })
}