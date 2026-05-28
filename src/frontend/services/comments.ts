import request from './api'

// FN-FE-004: Comment API Functions
// Responsibility: Provide comment management API calls for issue discussions

export interface Comment {
  id: number
  issue_id: number
  author: string
  content: string
  created_at: string
}

export interface CreateCommentRequest {
  content: string
}

export async function getComments(issueId: number): Promise<Comment[]> {
  return request<Comment[]>(`/issues/${issueId}/comments`)
}

export async function createComment(issueId: number, data: CreateCommentRequest): Promise<Comment> {
  return request<Comment>(`/issues/${issueId}/comments`, {
    method: 'POST',
    body: JSON.stringify(data),
  })
}