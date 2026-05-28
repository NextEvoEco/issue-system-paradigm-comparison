import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { useIssues } from '../contexts/IssueContext'
import { useAuth } from '../contexts/AuthContext'
import type { Issue } from '../services/issues'

export default function IssueListPage() {
  const { issues, loading, error, refreshIssues } = useIssues()
  const { user, logout } = useAuth()
  const navigate = useNavigate()
  const [filter, setFilter] = useState('All')
  const [search, setSearch] = useState('')

  const handleLogout = async () => {
    await logout()
    navigate('/login')
  }

  const filteredIssues = issues.filter((issue: Issue) => {
    const matchesFilter = filter === 'All' || issue.status === filter
    const matchesSearch = issue.title.toLowerCase().includes(search.toLowerCase())
    return matchesFilter && matchesSearch
  })

  useEffect(() => {
    refreshIssues()
  }, [refreshIssues])

  return (
    <div style={{ minHeight: '100vh', backgroundColor: '#0a0a0a' }}>
      {/* Navbar */}
      <nav style={{ backgroundColor: '#0a0a0a', borderBottom: '1px solid #333', padding: '0.75rem 1.5rem', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <h1 style={{ fontSize: '1.125rem', fontWeight: '600', color: '#ededed' }}>Issues</h1>
        <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
          <span style={{ fontSize: '0.875rem', color: '#a0a0a0' }}>{user?.username}</span>
          <button
            onClick={handleLogout}
            style={{ padding: '0.375rem 0.75rem', backgroundColor: '#0a0a0a', border: '1px solid #333', borderRadius: '4px', color: '#ededed', fontSize: '0.875rem', cursor: 'pointer' }}
          >
            Logout
          </button>
        </div>
      </nav>

      {/* Main Content */}
      <main style={{ maxWidth: '1200px', margin: '0 auto', padding: '2rem 1.5rem' }}>
        {/* Filters */}
        <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '1.5rem', gap: '1rem', flexWrap: 'wrap' }}>
          <div style={{ display: 'flex', gap: '0.5rem' }}>
            {['All', 'Open', 'In Progress', 'Done'].map((status) => (
              <button
                key={status}
                onClick={() => setFilter(status)}
                style={{
                  padding: '0.375rem 0.75rem',
                  backgroundColor: filter === status ? '#1a1a1a' : '#0a0a0a',
                  border: '1px solid #333',
                  borderRadius: '4px',
                  color: '#ededed',
                  fontSize: '0.875rem',
                  cursor: 'pointer',
                }}
              >
                {status}
              </button>
            ))}
          </div>
          <input
            type="text"
            placeholder="Search issues..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            style={{ padding: '0.375rem 0.75rem', backgroundColor: '#0a0a0a', border: '1px solid #333', borderRadius: '4px', color: '#ededed', fontSize: '0.875rem', minWidth: '250px' }}
          />
        </div>

        {/* Error State */}
        {error && (
          <div style={{ padding: '0.75rem', marginBottom: '1rem', backgroundColor: 'rgba(239, 68, 68, 0.1)', border: '1px solid #7f1d1d', borderRadius: '4px', color: '#fca5a5', fontSize: '0.875rem' }}>
            {error}
          </div>
        )}

        {/* Loading State */}
        {loading ? (
          <div style={{ textAlign: 'center', padding: '2rem', color: '#a0a0a0' }}>Loading issues...</div>
        ) : (
          /* Issues Table */
          <div style={{ backgroundColor: '#0a0a0a', border: '1px solid #333', borderRadius: '4px', overflow: 'hidden' }}>
            <table style={{ width: '100%', borderCollapse: 'collapse' }}>
              <thead>
                <tr style={{ borderBottom: '1px solid #333' }}>
                  <th style={{ padding: '0.75rem 1rem', textAlign: 'left', fontSize: '0.875rem', fontWeight: '500', color: '#a0a0a0' }}>ID</th>
                  <th style={{ padding: '0.75rem 1rem', textAlign: 'left', fontSize: '0.875rem', fontWeight: '500', color: '#a0a0a0' }}>Title</th>
                  <th style={{ padding: '0.75rem 1rem', textAlign: 'left', fontSize: '0.875rem', fontWeight: '500', color: '#a0a0a0' }}>Status</th>
                  <th style={{ padding: '0.75rem 1rem', textAlign: 'left', fontSize: '0.875rem', fontWeight: '500', color: '#a0a0a0' }}>Priority</th>
                  <th style={{ padding: '0.75rem 1rem', textAlign: 'left', fontSize: '0.875rem', fontWeight: '500', color: '#a0a0a0' }}>Assignee</th>
                  <th style={{ padding: '0.75rem 1rem', textAlign: 'left', fontSize: '0.875rem', fontWeight: '500', color: '#a0a0a0' }}>Created</th>
                </tr>
              </thead>
              <tbody>
                {filteredIssues.map((issue: Issue) => (
                  <tr
                    key={issue.id}
                    onClick={() => navigate(`/issues/${issue.id}`)}
                    style={{ borderBottom: '1px solid #333', cursor: 'pointer', hover: { backgroundColor: '#1a1a1a' } }}
                  >
                    <td style={{ padding: '0.75rem 1rem', fontSize: '0.875rem', color: '#a0a0a0' }}>#{issue.id}</td>
                    <td style={{ padding: '0.75rem 1rem', fontSize: '0.875rem', color: '#ededed' }}>{issue.title}</td>
                    <td style={{ padding: '0.75rem 1rem', fontSize: '0.875rem' }}>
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
                    </td>
                    <td style={{ padding: '0.75rem 1rem', fontSize: '0.875rem', color: '#ededed' }}>{issue.priority}</td>
                    <td style={{ padding: '0.75rem 1rem', fontSize: '0.875rem', color: '#a0a0a0' }}>{issue.assignee || 'Unassigned'}</td>
                    <td style={{ padding: '0.75rem 1rem', fontSize: '0.875rem', color: '#a0a0a0' }}>{new Date(issue.created_at).toLocaleDateString()}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            {filteredIssues.length === 0 && (
              <div style={{ padding: '2rem', textAlign: 'center', color: '#a0a0a0', fontSize: '0.875rem' }}>
                No issues found
              </div>
            )}
          </div>
        )}
      </main>
    </div>
  )
}