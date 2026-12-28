const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8080'

const TOKEN_KEY = 'ranobe-api-token'

function loadToken() {
  if (typeof window === 'undefined') return null
  try {
    return window.localStorage.getItem(TOKEN_KEY)
  } catch {
    return null
  }
}

function persistToken(token) {
  if (typeof window === 'undefined') return
  try {
    if (token) window.localStorage.setItem(TOKEN_KEY, token)
    else window.localStorage.removeItem(TOKEN_KEY)
  } catch {
    return
  }
}

let authToken = loadToken()

export function setAuthToken(token) {
  authToken = token
  persistToken(token)
}

export function clearAuthToken() {
  authToken = null
  persistToken(null)
}

export function hasAuthToken() {
  return !!authToken
}

export function getAuthUserId() {
  if (!authToken) return null
  try {
    const payload = authToken.split('.')[1]
    if (!payload) return null
    const base64 = payload.replace(/-/g, '+').replace(/_/g, '/')
    const padded = base64.padEnd(Math.ceil(base64.length / 4) * 4, '=')
    const decoded = JSON.parse(atob(padded))
    const id = Number(decoded?.sub)
    return Number.isFinite(id) ? id : (decoded?.sub ?? null)
  } catch {
    return null
  }
}

let refreshPromise = null

async function refreshAccessToken() {
  if (!refreshPromise) {
    refreshPromise = fetch(`${BASE_URL}/api/v1/auth/refresh`, {
      method: 'POST',
      credentials: 'include',
    })
      .then(async (response) => {
        if (!response.ok) {
          clearAuthToken()
          return null
        }
        const text = await response.text()
        if (!text) return null
        const json = JSON.parse(text)
        const token = json?.data?.access_token || json?.access_token
        if (token) setAuthToken(token)
        return token || null
      })
      .catch(() => null)
      .finally(() => {
        refreshPromise = null
      })
  }
  return refreshPromise
}

export class ApiError extends Error {
  constructor(message, status, data) {
    super(message)
    this.name = 'ApiError'
    this.status = status
    this.data = data
  }
}

export async function request(endpoint, options = {}, canRetry = true) {
  const url = `${BASE_URL}${endpoint}`
  const headers = {
    ...options.headers,
  }

  if (authToken) {
    headers['Authorization'] = `Bearer ${authToken}`
  }

  const config = {
    credentials: 'include',
    ...options,
    headers,
  }

  const isJsonBody =
    config.body &&
    typeof config.body === 'object' &&
    (Array.isArray(config.body) || Object.getPrototypeOf(config.body) === Object.prototype)

  if (isJsonBody) {
    config.headers['Content-Type'] = 'application/json'
    config.body = JSON.stringify(config.body)
  }

  let response
  try {
    response = await fetch(url, config)
  } catch (err) {
    throw new ApiError(err.message || 'Сетевая ошибка', 0, null)
  }

  if (response.status === 401 && canRetry && !endpoint.startsWith('/api/v1/auth/') && authToken) {
    const refreshed = await refreshAccessToken()
    if (refreshed) {
      return request(endpoint, options, false)
    }
  }

  if (!response.ok) {
    let errorData = null
    try {
      errorData = await response.json()
    } catch {
      // response body is not JSON
    }
    const message =
      errorData?.message ||
      (Array.isArray(errorData?.detail) ? errorData.detail[0]?.msg : null) ||
      `Ошибка ${response.status}`
    throw new ApiError(message, response.status, errorData)
  }

  if (response.status === 204) {
    return null
  }

  const responseText = await response.text()
  if (!responseText) return null

  const json = JSON.parse(responseText)

  if (json && typeof json === 'object' && 'data' in json) {
    return json.data
  }

  return json
}

export function get(endpoint, options = {}) {
  return request(endpoint, { ...options, method: 'GET' })
}

export function post(endpoint, body, options = {}) {
  return request(endpoint, { ...options, method: 'POST', body })
}

export function put(endpoint, body, options = {}) {
  return request(endpoint, { ...options, method: 'PUT', body })
}

export function patch(endpoint, body, options = {}) {
  return request(endpoint, { ...options, method: 'PATCH', body })
}

export function del(endpoint, options = {}) {
  return request(endpoint, { ...options, method: 'DELETE' })
}

export async function getAllPages(endpoint, options = {}) {
  const limit = 100
  const separator = endpoint.includes('?') ? '&' : '?'
  let offset = 0
  let pages = 0
  const all = []
  while (pages < 100) {
    const page = await get(`${endpoint}${separator}limit=${limit}&offset=${offset}`, options)
    if (!Array.isArray(page) || !page.length) break
    all.push(...page)
    if (page.length < limit) break
    offset += limit
    pages += 1
  }
  return all
}
