/**
 * Comment List Component
 *
 * Trace ID: CODE-FE-COMP-COMMENT-LIST-001
 * SDS Trace: SDS-DES-FE-002
 * CAS Trace: CAS-AC-004
 */

import { useState, FormEvent } from 'react';
import type { Comment } from '../../types/comment.types';
import { useCommentContext } from '../../store/commentSlice';

/**
 * Comment list props
 */
export interface CommentListProps {
  issueId: number;
  comments: Comment[];
}

/**
 * Comment list component for displaying and adding comments
 * Trace: CL-FE-ISSUE-005, TEST-E2E-004, TEST-E2E-010
 */
export function CommentList({ issueId, comments }: CommentListProps): React.JSX.Element {
  const { createComment, loading, error, clearError } = useCommentContext();
  const [newComment, setNewComment] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleSubmit = async (e: FormEvent): Promise<void> => {
    e.preventDefault();

    if (!newComment.trim()) return;

    setIsSubmitting(true);
    clearError();

    try {
      await createComment(issueId, { content: newComment.trim() });
      setNewComment('');
    } catch (err: any) {
      // Error is handled by the context
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="bg-white border border-gray-200 rounded-lg p-6">
      <h2 className="text-lg font-semibold mb-4">
        Comments ({comments.length})
      </h2>

      {/* Add comment form */}
      <form onSubmit={handleSubmit} className="mb-6">
        <textarea
          value={newComment}
          onChange={(e) => setNewComment(e.target.value)}
          placeholder="Add a comment..."
          disabled={isSubmitting || loading}
          rows={3}
          className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        <div className="flex justify-end mt-2">
          <button
            type="submit"
            disabled={!newComment.trim() || isSubmitting || loading}
            className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {isSubmitting ? 'Adding...' : 'Add Comment'}
          </button>
        </div>
        {error && (
          <p className="mt-2 text-sm text-red-600">{error}</p>
        )}
      </form>

      {/* Comments list */}
      {comments.length === 0 ? (
        <p className="text-gray-500 text-center py-4">No comments yet</p>
      ) : (
        <div className="space-y-4">
          {comments.map((comment) => (
            <div
              key={comment.id}
              className="border-b border-gray-100 pb-4 last:border-b-0 last:pb-0"
            >
              <div className="flex items-center justify-between mb-1">
                <span className="font-medium text-gray-800">User {comment.user_id}</span>
                <span className="text-sm text-gray-500">
                  {new Date(comment.created_at).toLocaleString()}
                </span>
              </div>
              <p className="text-gray-700">{comment.content}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
