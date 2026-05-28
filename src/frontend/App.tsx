import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider, useAuth } from './contexts/AuthContext'
import { IssueProvider } from './contexts/IssueContext'
import LoginPage from './pages/LoginPage'
import IssueListPage from './pages/IssueListPage'
import IssueDetailPage from './pages/IssueDetailPage'
import './App.css'

// CL-FE-003: Main Application Component
// Responsibility: Main application component with routing and global providers

// 受保護的路由組件
function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { user, loading } = useAuth()

  if (loading) {
    return <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', minHeight: '100vh', color: '#a0a0a0' }}>Loading...</div>
  }

  if (!user) {
    return <Navigate to="/login" replace />
  }

  return <>{children}</>
}

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route path="/issues" element={
            <ProtectedRoute>
              <IssueProvider>
                <IssueListPage />
              </IssueProvider>
            </ProtectedRoute>
          } />
          <Route path="/issues/:id" element={
            <ProtectedRoute>
              <IssueProvider>
                <IssueDetailPage />
              </IssueProvider>
            </ProtectedRoute>
          } />
          <Route path="/" element={<Navigate to="/issues" replace />} />
        </Routes>
      </AuthProvider>
    </BrowserRouter>
  )
}

export default App