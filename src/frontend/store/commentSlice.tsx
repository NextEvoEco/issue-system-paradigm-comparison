/**
 * Comment State Management
 *
 * Trace ID: CODE-FE-STATE-COMMENT-001
 * SDS Trace: SDS-DES-FE-003
 * CAS Trace: CAS-AC-005
 */

import { createContext, useContext, useState, useCallback, ReactNode, useEffect } from 'react';
import type { Comment, CommentCreate } from '../types/comment.types';
import * as commentService from '../services/comment.service';

/**
 * Comment context value interface
 */
export interface CommentContextValue {
  comments: Comment[];
  loading: boolean;
  error: string | null;
  fetchComments: (issueId: number) => Promise<void>;
  createComment: (issueId: number, data: CommentCreate) => Promise<void>;
  clearError: () => void;
}

/**
 * Comment context
 */
export const CommentContext = createContext<CommentContextValue | null>(null);

/**
 * Comment Provider props
 */
interface CommentProviderProps {
  children: ReactNode;
}

/**
 * Comment Provider component
 */
export function CommentProvider({ children }: CommentProviderProps): React.JSX.Element {
  const [comments, setComments] = useState<Comment[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  /**
   * Fetch comments for an issue
   */
  const fetchComments = useCallback(async (issueId: number): Promise<void> => {
    setLoading(true);
    setError(null);
    try {
      const fetchedComments = await commentService.listComments(issueId);
      setComments(fetchedComments);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch comments');
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * Create a new comment
   */
  const createComment = useCallback(async (issueId: number, data: CommentCreate): Promise<void> => {
    setLoading(true);
    setError(null);
    try {
      const newComment = await commentService.createComment(issueId, data);
      setComments(prev => [...prev, newComment]);
    } catch (err: any) {
      setError(err.message || 'Failed to create comment');
    } finally {
      setLoading(false);
    }
  }, []);

  /**
   * Clear error
   */
  const clearError = useCallback((): void => {
    setError(null);
  }, []);

  const value: CommentContextValue = {
    comments,
    loading,
    error,
    fetchComments,
    createComment,
    clearError
  };

  return (
    <CommentContext.Provider value={value}>
      {children}
    </CommentContext.Provider>
  );
}

/**
 * Hook to use comment context
 */
export function useCommentContext(): CommentContextValue {
  const context = useContext(CommentContext);
  if (!context) {
    throw new Error('useCommentContext must be used within CommentProvider');
  }
  return context;
}
