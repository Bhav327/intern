import { createContext, useContext, useState } from 'react'
import { api, setToken } from '../services/api.js'
const AuthContext = createContext(null)
export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => { try { return JSON.parse(localStorage.getItem('internpilot_user')) } catch { return null } })
  async function authenticate(path, payload) {
    const result = await api(path, { method: 'POST', body: JSON.stringify(payload) })
    setToken(result.access_token); setUser(result.user); localStorage.setItem('internpilot_user', JSON.stringify(result.user)); return result.user
  }
  async function login(payload) { return authenticate('/auth/login', payload) }
  async function register(payload) { return authenticate('/auth/register', payload) }
  function logout() { setToken(null); localStorage.removeItem('internpilot_user'); setUser(null) }
  return <AuthContext.Provider value={{ user, login, register, logout }}>{children}</AuthContext.Provider>
}
export function useAuth() { return useContext(AuthContext) }
