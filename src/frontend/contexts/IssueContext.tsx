import React, { createContext, useContext, useState, useEffect } from 'react'
import { getIssues, getIssueById } from '../services/api'

// CL-FE-002: Issue Context Class
// Responsibility: Provide global issue state and issue data operations

interface Issue {
  id: number
  title: string
  description: string
  status: string
  priority: string
  assignee: string | null
  reporter: string
  created_at: string
  updated_at: string
}

interface IssueContextType {
  issues: Issue[]
  loading: boolean
  error: string | null
  refreshIssues: () => Promise<void>
  getIssue: (id: number) => Promise<Issue | null>
}

const IssueContext = createContext<IssueContextType | undefined>(undefined)

export const useIssues = () => {
  const context = useContext(IssueContext)
  if (context === undefined) {
    throw new Error('useIssues must be used within an IssueProvider')
  }
  return context
}

export const IssueProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [issues, setIssues] = useState<Issue[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const refreshIssues = async () => {
    setLoading(true)
    setError(null)
    try {
      const data = await getIssues()
      setIssues(data)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch issues')
    } finally {
      setLoading(false)
    }
  }

  const getIssue = async (id: number): Promise<Issue | null> => {
    try {
      return await getIssueById(id)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch issue')
      return null
    }
  }

  useEffect(() => {
    refreshIssues()
  }, [])

  return (
    <IssueContext.Provider value={{ issues, loading, error, refreshIssues, getIssue }}>
      {children}
    </IssueContext.Provider>
  )
}