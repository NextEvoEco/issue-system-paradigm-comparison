import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

// FL-FE-001: Application Entry Point File
// Responsibility: Initialize the React application and mount it to the DOM

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)