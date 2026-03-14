import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
})

// ─── Token management ────────────────────────────

let token = localStorage.getItem('trendsee_token') || ''

export function setToken(newToken) {
  token = newToken
  localStorage.setItem('trendsee_token', newToken)
}

export function getToken() {
  return token
}

export function clearToken() {
  token = ''
  localStorage.removeItem('trendsee_token')
}

// Автоматически подставляем токен в заголовки.
api.interceptors.request.use((config) => {
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// ─── Users API ───────────────────────────────────

export async function createUser(name) {
  const { data } = await api.post('/users', { name })
  setToken(data.token)
  return data
}

export async function getTokenById(userId) {
  const { data } = await api.get(`/users/${userId}/token`)
  setToken(data.token)
  return data
}

export async function updateUser(name) {
  const { data } = await api.patch('/users/me', { name })
  return data
}

export async function deleteUser() {
  await api.delete('/users/me')
  clearToken()
}

// ─── Publications API ────────────────────────────

export async function createPublication(title, text) {
  const { data } = await api.post('/publications', { title, text })
  return data
}

export async function updatePublication(id, payload) {
  const { data } = await api.patch(`/publications/${id}`, payload)
  return data
}

export async function deletePublication(id) {
  await api.delete(`/publications/${id}`)
}

export async function getPublications(userId, page = 1, perPage = 10) {
  const { data } = await api.get(`/publications/user/${userId}`, {
    params: { page, per_page: perPage },
  })
  return data
}

export default api
