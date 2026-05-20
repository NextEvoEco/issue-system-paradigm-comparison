/**
 * Comment Service
 * Trace IDs: FN-FE-COMMENT-001, FN-FE-COMMENT-002
 */

import apiClient from './api';
import type { Comment, CommentCreateRequest } from '../types';

/**
 * Comment service for CRUD operations
 * Trace ID: FN-FE-COMMENT-001, FN-FE-COMMENT-002
 * CIS: DC-DATA-001, DC-DATA-003, DC-API-001, DC-API-002
 */
class CommentService {
  /**
   * Get comments for an issue
   * Trace ID: FN-FE-COMMENT-001
   * CIS: DC-DATA-002
   */
  async getComments(issueId: number): Promise<Comment[]> {
    return apiClient.get<Comment[]>(`/api/issues/${issueId}/comments`);
  }

  /**
   * Create new comment for an issue
   * Trace ID: FN-FE-COMMENT-002
   * CIS: DC-DATA-003
   */
  async createComment(issueId: number, data: CommentCreateRequest): Promise<Comment> {
    return apiClient.post<Comment>(`/api/issues/${issueId}/comments`, data);
  }

  /**
   * Delete comment (not implemented in API yet)
   * Trace ID: FN-FE-COMMENT-002
   */
  async deleteComment(issueId: number, commentId: number): Promise<void> {
    // Note: API endpoint not implemented in current version
    // This is a placeholder for future implementation
    throw new Error('Delete comment not implemented');
  }
}

// Create singleton instance
export const commentService = new CommentService();

export default CommentService;
