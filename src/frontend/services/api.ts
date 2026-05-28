// FN-FE-001: API Client Function
// Responsibility: Provide base HTTP client for API communication with error handling and session management

const API_BASE_URL = 'http://localhost:8000/api'

interface ErrorResponse {
  detail: string
}

async function request<T>(endpoint: string, options?: RequestInit): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`
  const response = await fetch(url, {
    ...options,
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
      ...options?.headers,
    },
  })

  if (!response.ok) {
    const error: ErrorResponse = await response.json()
    throw new Error(error.detail || 'Request failed')
  }

  return response.json()
}

export default request