const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'
export function getToken() { return localStorage.getItem('internpilot_token') }
export function setToken(token) { token ? localStorage.setItem('internpilot_token', token) : localStorage.removeItem('internpilot_token') }
export async function api(path, options = {}) {
  const headers = { ...(options.body instanceof FormData ? {} : { 'Content-Type': 'application/json' }), ...(options.headers || {}) }
  const token = getToken()
  if (token) headers.Authorization = `Bearer ${token}`
  const response = await fetch(`${API_BASE}${path}`, { ...options, headers })
  const data = response.status === 204 ? null : await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(data.detail || data.message || `Request failed (${response.status})`)
  return data
}
