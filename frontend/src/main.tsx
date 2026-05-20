/**
 * Application Entry Point
 * Trace IDs: CAS-AC-001
 */

import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

/**
 * Render the application
 * Trace ID: CAS-AC-001
 */
ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
