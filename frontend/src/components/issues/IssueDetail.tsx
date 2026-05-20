/**
 * Issue Detail Component
 * Trace IDs: CL-FE-ISSUE-002, CAS-DC-001
 */

import React, { useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { useIssues, useComments } from '../hooks';
import { useAuth } from '../context/AuthContext';
import type { IssueStatus, IssuePriority } from '../types';

/**
 * Issue detail component displaying single issue with comments
 * Trace ID: CL-FE-ISSUE-002
 * CIS: DC-UI-001, DC-UI-003
 */
export const IssueDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const { user } = useAuth();
  const { currentIssue, loadIssue, deleteIssue, loading: issueLoading } = useIssues();
  const { comments, loadComments, createComment, loading: commentLoading } = useComments(Number(id));
  const [commentText, setCommentText] = React.useState('');
  const [commentError, setCommentError] = React.useState<string | null>(null);

  useEffect(() => {
    if (id) {
      loadIssue(Number(id));
      loadComments();
    }
  }, [id, loadIssue, loadComments]);

  const handleDelete = async () => {
    if (!currentIssue) return;
    if (window.confirm('Are you sure you want to delete this issue?')) {
      try {
        await deleteIssue(currentIssue.id);
        navigate('/issues');
      } catch (error) {
        alert('Failed to delete issue');
      }
    }
  };

  const handleAddComment = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!commentText.trim()) return;

    setCommentError(null);
    try {
      await createComment({ text: commentText });
      setCommentText('');
    } catch (error) {
      setCommentError(error instanceof Error ? error.message : 'Failed to add comment');
    }
  };

  const getStatusColor = (status: IssueStatus): string => {
    const colors = {
      'Open': 'bg-green-100 text-green-800',
      'In Progress': 'bg-blue-100 text-blue-800',
      'Resolved': 'bg-yellow-100 text-yellow-800',
      'Closed': 'bg-gray-100 text-gray-800',
    };
    return colors[status];
  };

  const getPriorityColor = (priority: IssuePriority): string => {
    const colors = {
      'Low': 'bg-gray-100 text-gray-800',
      'Medium': 'bg-yellow-100 text-yellow-800',
      'High': 'bg-orange-100 text-orange-800',
      'Critical': 'bg-red-100 text-red-800',
    };
    return colors[priority];
  };

  if (issueLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
      </div>
    );
  }

  if (!currentIssue) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Issue not found</h2>
          <Link to="/issues" className="text-indigo-600 hover:text-indigo-900">
            Back to Issues
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="mb-6">
          <Link to="/issues" className="text-indigo-600 hover:text-indigo-900">
            ← Back to Issues
          </Link>
        </div>

        {/* Issue Details */}
        <div className="bg-white shadow rounded-lg p-6 mb-6">
          <div className="flex justify-between items-start mb-4">
            <h1 className="text-3xl font-bold text-gray-900 flex-1">
              {currentIssue.title}
            </h1>
            <div className="flex gap-2 ml-4">
              <Link
                to={`/issues/${currentIssue.id}/edit`}
                className="px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700"
              >
                Edit
              </Link>
              <button
                onClick={handleDelete}
                className="px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-red-600 hover:bg-red-700"
              >
                Delete
              </button>
            </div>
          </div>

          <div className="flex gap-2 mb-4">
            <span className={`px-3 py-1 rounded-full text-xs font-medium ${getStatusColor(currentIssue.status)}`}>
              {currentIssue.status}
            </span>
            <span className={`px-3 py-1 rounded-full text-xs font-medium ${getPriorityColor(currentIssue.priority)}`}>
              {currentIssue.priority}
            </span>
          </div>

          <div className="prose max-w-none mb-6">
            <p className="text-gray-700 whitespace-pre-wrap">
              {currentIssue.description || 'No description provided'}
            </p>
          </div>

          <div className="text-sm text-gray-500">
            <p>Reporter ID: {currentIssue.reporter_id}</p>
            {currentIssue.assignee_id && <p>Assignee ID: {currentIssue.assignee_id}</p>}
            <p>Created: {currentIssue.created_at ? new Date(currentIssue.created_at).toLocaleString() : 'N/A'}</p>
          </div>
        </div>

        {/* Comments Section */}
        <div className="bg-white shadow rounded-lg p-6">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Comments</h2>

          {/* Add Comment Form */}
          <form onSubmit={handleAddComment} className="mb-6">
            {commentError && (
              <div className="bg-red-50 border border-red-400 text-red-700 px-4 py-3 rounded mb-4">
                {commentError}
              </div>
            )}
            <div className="flex flex-col gap-3">
              <textarea
                rows={3}
                className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-indigo-500"
                placeholder="Add a comment..."
                value={commentText}
                onChange={(e) => setCommentText(e.target.value)}
              />
              <button
                type="submit"
                disabled={commentLoading || !commentText.trim()}
                className="self-end px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-indigo-600 hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {commentLoading ? 'Adding...' : 'Add Comment'}
              </button>
            </div>
          </form>

          {/* Comments List */}
          {commentLoading ? (
            <div className="flex justify-center py-8">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-indigo-600"></div>
            </div>
          ) : comments.length === 0 ? (
            <p className="text-gray-500 text-center py-8">No comments yet</p>
          ) : (
            <div className="space-y-4">
              {comments.map((comment) => (
                <div key={comment.id} className="border-b border-gray-200 pb-4 last:border-0">
                  <div className="flex justify-between items-start mb-2">
                    <span className="font-medium text-gray-900">
                      User {comment.user_id}
                    </span>
                    <span className="text-sm text-gray-500">
                      {comment.created_at ? new Date(comment.created_at).toLocaleString() : 'N/A'}
                    </span>
                  </div>
                  <p className="text-gray-700 whitespace-pre-wrap">{comment.text}</p>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
