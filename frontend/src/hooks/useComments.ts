/**
 * Comment Management Hook
 * Trace IDs: FN-FE-COMMENT-001, FN-FE-COMMENT-002
 */

import { useState, useCallback } from 'react';
import { commentService } from '../services';
import type { Comment, CommentCreateRequest } from '../types';

/**
 * Custom hook for comment management
 * Trace ID: FN-FE-COMMENT-001, FN-FE-COMMENT-002
 * CIS: DC-DATA-001, DC-UI-001
 */
export const useComments = (issueId: number) => {
  const [comments, setComments] = useState<Comment[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  /**
   * Load comments for an issue
   * Trace ID: FN-FE-COMMENT-001
   * CIS: DC-DATA-002
   */
  const loadComments = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await commentService.getComments(issueId);
      setComments(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load comments');
    } finally {
      setLoading(false);
    }
  }, [issueId]);

  /**
   * Create new comment
   * Trace ID: FN-FE-COMMENT-002
   * CIS: DC-DATA-003
   */
  const createComment = useCallback(async (data: CommentCreateRequest) => {
    setLoading(true);
    setError(null);
    try {
      const newComment = await commentService.createComment(issueId, data);
      setComments(prev => [...prev, newComment]);
      return newComment;
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Failed to create comment';
      setError(errorMessage);
      throw new Error(errorMessage);
    } finally {
      setLoading(false);
    }
  }, [issueId]);

  return {
    comments,
    loadComments,
    createComment,
    loading,
    error,
  };
};
