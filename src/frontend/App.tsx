import { BrowserRouter, Routes, Route } from 'react-router-dom'
import { AuthProvider } from './contexts/AuthContext'
import { IssueProvider } from './contexts/IssueContext'
import LoginPage from './pages/LoginPage'
import IssueListPage from './pages/IssueListPage'
import IssueDetailPage from './pages/IssueDetailPage'
import './App.css'

// CL-FE-003: Main Application Component
// Responsibility: Main application component with routing and global providers

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <IssueProvider>
          <div className="min-h-screen bg-background">
            <Routes>
              <Route path="/login" element={<LoginPage />} />
              <Route path="/issues" element={<IssueListPage />} />
              <Route path="/issues/:id" element={<IssueDetailPage />} />
              <Route path="/" element={<IssueListPage />} />
            </Routes>
          </div>
        </IssueProvider>
      </AuthProvider>
    </BrowserRouter>
  )
}

export default App