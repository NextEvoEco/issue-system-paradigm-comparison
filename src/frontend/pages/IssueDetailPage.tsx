import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { useIssues } from '../contexts/IssueContext'
import { useAuth } from '../contexts/AuthContext'
import { createComment } from '../services/comments'
import type { Issue, Comment } from '../services/issues'

export default function IssueDetailPage() {
  const { id } = useParams<{ id: string }>()
  const { getIssue } = useIssues()
  const { user } = useAuth()
  const navigate = useNavigate()
  const [issue, setIssue] = useState<Issue | null>(null)
  const [comments, setComments] = useState<Comment[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [newComment, setNewComment] = useState('')
  const [commentLoading, setCommentLoading] = useState(false)

  useEffect(() => {
    const loadIssue = async () => {
      if (!id) return
      try {
        const issueData = await getIssue(parseInt(id))
        setIssue(issueData)
        // Load comments
        const response = await fetch(`http://localhost:8000/api/issues/${id}/comments`, {
          credentials: 'include'
        })
        if (response.ok) {
          const commentsData = await response.json()
          setComments(commentsData)
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load issue')
      } finally {
        setLoading(false)
      }
    }
    loadIssue()
  }, [id, getIssue])

  const handleSubmitComment = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!newComment.trim() || !id) return

    setCommentLoading(true)
    try {
      const comment = await createComment(parseInt(id), { content: newComment })
      setComments([...comments, comment])
      setNewComment('')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to post comment')
    } finally {
      setCommentLoading(false)
    }
  }

  if (loading) {
    return (
      <div style={{ minHeight: '100vh', backgroundColor: '#0a0a0a', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ color: '#a0a0a0' }}>Loading issue...</div>
      </div>
    )
  }

  if (error || !issue) {
    return (
      <div style={{ minHeight: '100vh', backgroundColor: '#0a0a0a', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ padding: '1rem', backgroundColor: 'rgba(239, 68, 68, 0.1)', border: '1px solid #7f1d1d', borderRadius: '4px', color: '#fca5a5' }}>
          {error || 'Issue not found'}
        </div>
      </div>
    )
  }

  return (
    <div style={{ minHeight: '100vh', backgroundColor: '#0a0a0a' }}>
      {/* Navbar */}
      <nav style={{ backgroundColor: '#0a0a0a', borderBottom: '1px solid #333', padding: '0.75rem 1.5rem', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <button
          onClick={() => navigate('/issues')}
          style={{ padding: '0.375rem 0.75rem', backgroundColor: '#0a0a0a', border: '1px solid #333', borderRadius: '4px', color: '#ededed', fontSize: '0.875rem', cursor: 'pointer' }}
        >
          ← Back to Issues
        </button>
        <div style={{ fontSize: '0.875rem', color: '#a0a0a0' }}>Issue #{issue.id}</div>
      </nav>

      {/* Main Content */}
      <main style={{ maxWidth: '900px', margin: '0 auto', padding: '2rem 1.5rem' }}>
        {/* Issue Details */}
        <div style={{ marginBottom: '2rem' }}>
          <h1 style={{ fontSize: '1.5rem', fontWeight: '600', marginBottom: '1rem', color: '#ededed' }}>{issue.title}</h1>
          <div style={{ display: 'flex', gap: '0.5rem', marginBottom: '1rem' }}>
            <span style={{
              padding: '0.25rem 0.5rem',
              borderRadius: '9999px',
              fontSize: '0.75rem',
              fontWeight: '500',
              backgroundColor: issue.status === 'Done' ? '#064e3b' : issue.status === 'In Progress' ? '#1e3a8a' : '#7f1d1d',
              color: issue.status === 'Done' ? '#6ee7b7' : issue.status === 'In Progress' ? '#93c5fd' : '#fca5a5'
            }}>
              {issue.status}
            </span>
            <span style={{
              padding: '0.25rem 0.5rem',
              borderRadius: '9999px',
              fontSize: '0.75rem',
              fontWeight: '500',
              backgroundColor: issue.priority === 'High' ? '#7f1d1d' : issue.priority === 'Medium' ? '#1e3a8a' : '#064e3b',
              color: issue.priority === 'High' ? '#fca5a5' : issue.priority === 'Medium' ? '#93c5fd' : '#6ee7b7'
            }}>
              {issue.priority}
            </span>
          </div>
          <p style={{ lineHeight: '1.6', color: '#a0a0a0', marginBottom: '1rem' }}>
            {issue.description || 'No description provided.'}
          </p>
          <div style={{ display: 'flex', gap: '1.5rem', fontSize: '0.875rem', color: '#a0a0a0' }}>
            <div>
              <span style={{ fontWeight: '500' }}>Reporter:</span> {issue.reporter}
            </div>
            <div>
              <span style={{ fontWeight: '500' }}>Assignee:</span> {issue.assignee || 'Unassigned'}
            </div>
            <div>
              <span style={{ fontWeight: '500' }}>Created:</span> {new Date(issue.created_at).toLocaleString()}
            </div>
          </div>
        </div>

        {/* Comments Section */}
        <div>
          <h2 style={{ fontSize: '1.125rem', fontWeight: '600', marginBottom: '1rem', color: '#ededed' }}>Comments</h2>

          {/* Comment Form */}
          {user && (
            <form onSubmit={handleSubmitComment} style={{ marginBottom: '1.5rem' }}>
              <textarea
                value={newComment}
                onChange={(e) => setNewComment(e.target.value)}
                placeholder="Add a comment..."
                required
                style={{
                  width: '100%',
                  minHeight: '80px',
                  padding: '0.75rem',
                  backgroundColor: '#0a0a0a',
                  border: '1px solid #333',
                  borderRadius: '4px',
                  color: '#ededed',
                  fontSize: '0.875rem',
                  marginBottom: '0.75rem',
                  resize: 'vertical'
                }}
              />
              <button
                type="submit"
                disabled={commentLoading || !newComment.trim()}
                style={{
                  padding: '0.5rem 1rem',
                  backgroundColor: '#ededed',
                  color: '#0a0a0a',
                  border: 'none',
                  borderRadius: '4px',
                  fontSize: '0.875rem',
                  fontWeight: '500',
                  cursor: commentLoading || !newComment.trim() ? 'not-allowed' : 'pointer',
                  opacity: commentLoading || !newComment.trim() ? 0.5 : 1
                }}
              >
                {commentLoading ? 'Posting...' : 'Post Comment'}
              </button>
            </form>
          )}

          {/* Comments List */}
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {comments.length === 0 ? (
              <div style={{ padding: '1rem', textAlign: 'center', color: '#a0a0a0', fontSize: '0.875rem', border: '1px solid #333', borderRadius: '4px' }}>
                No comments yet
              </div>
            ) : (
              comments.map((comment: Comment) => (
                <div
                  key={comment.id}
                  style={{ padding: '0.75rem 1rem', backgroundColor: '#0a0a0a', border: '1px solid #333', borderRadius: '4px' }}
                >
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                    <span style={{ fontSize: '0.875rem', fontWeight: '500', color: '#ededed' }}>{comment.author}</span>
                    <span style={{ fontSize: '0.75rem', color: '#a0a0a0' }}>{new Date(comment.created_at).toLocaleString()}</span>
                  </div>
                  <p style={{ lineHeight: '1.5', color: '#a0a0a0', fontSize: '0.875rem' }}>{comment.content}</p>
                </div>
              ))
            )}
          </div>
        </div>
      </main>
    </div>
  )
}