/**
 * Application Entry Point
 *
 * Trace ID: CODE-FE-MAIN-001
 * SDS Trace: SDS-DES-FE-001
 * CAS Trace: CAS-AC-004
 */

import { StrictMode, useEffect } from 'react';
import { createRoot } from 'react-dom/client';
import { BrowserRouter } from 'react-router-dom';
import { AuthProvider, IssueProvider, CommentProvider } from './store';
import App from './App';
import './assets/styles/global.css';

/**
 * Check authentication on app load
 */
function RootApp(): React.JSX.Element {
  useEffect(() => {
    // Check if user is already authenticated
    const token = localStorage.getItem('auth_token');
    if (token) {
      // Token exists, user state will be set by AuthProvider
    }
  }, []);

  return (
    <StrictMode>
      <BrowserRouter>
        <AuthProvider>
          <IssueProvider>
            <CommentProvider>
              <App />
            </CommentProvider>
          </IssueProvider>
        </AuthProvider>
      </BrowserRouter>
    </StrictMode>
  );
}

// Create root and render app
const container = document.getElementById('root');
if (container) {
  const root = createRoot(container);
  root.render(<RootApp />);
}
