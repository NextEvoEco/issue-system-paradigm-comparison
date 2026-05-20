/**
 * Comment Service
 *
 * Trace ID: CODE-FE-SERVICE-COMMENT-001
 * SDS Trace: SDS-INT-FE-001
 * CAS Trace: CAS-INT-004
 */

import apiClient from './api';
import type { Comment, CommentCreate } from '../types/comment.types';

/**
 * List comments for an issue
 * Trace: TEST-FE-INT-005, API-COMMENT-001
 */
export async function listComments(issueId: number): Promise<Comment[]> {
  const response = await apiClient.get<Comment[]>(`/issues/${issueId}/comments`);
  return response.data;
}

/**
 * Create a new comment
 * Trace: API-COMMENT-001
 */
export async function createComment(issueId: number, data: CommentCreate): Promise<Comment> {
  const response = await apiClient.post<Comment>(`/issues/${issueId}/comments`, data);
  return response.data;
}
