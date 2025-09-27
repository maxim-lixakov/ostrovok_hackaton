export type LoginRequest = {
  email: string
  password: string
}

export type LoginResponse = {
  token: string
  user: {
    id: number
    email: string
    first_name?: string
    last_name?: string
  }
}

export type MeResponse = {
  user: {
    id: number
    email: string
    first_name?: string
    last_name?: string
  }
  profile: {
    ostrovok_rating: number
    booking_count: number
    is_secret_guest: boolean
  }
}

export type EligibilityResponse = {
  eligible: boolean
  message: string
  reasons?: string[]
}

export type ApplicationResponse = {
  message: string
  application_id?: number
  status?: string
}

// Use environment variable or detect if we're in production
const API_BASE = import.meta.env.VITE_API_BASE_URL || 
  (window.location.protocol === 'https:' ? 'https://mtsetl.ru/api' : 'http://localhost:8000/api')

function authHeader() {
  const token = localStorage.getItem('auth_token')
  return token ? { Authorization: `Token ${token}` } : {}
}

export async function login(body: LoginRequest): Promise<LoginResponse> {
  console.log('Attempting login to:', `${API_BASE}/auth/login/`)
  console.log('Request body:', body)
  
  const res = await fetch(`${API_BASE}/auth/login/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  })
  
  console.log('Response status:', res.status)
  console.log('Response ok:', res.ok)
  
  if (!res.ok) {
    const text = await res.text()
    console.error('Login failed:', text)
    throw new Error(text || 'Login failed')
  }
  
  const response = await res.json()
  console.log('Login successful:', response)
  // Store token for future requests
  localStorage.setItem('auth_token', response.token)
  return response
}

export async function me(): Promise<MeResponse> {
  const res = await fetch(`${API_BASE}/auth/me/`, {
    headers: { ...authHeader() }
  })
  
  if (!res.ok) throw new Error('Unauthorized')
  return res.json()
}

export async function checkEligibility(): Promise<EligibilityResponse> {
  const res = await fetch(`${API_BASE}/check-eligibility/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', ...authHeader() }
  })
  
  if (!res.ok) {
    const text = await res.text()
    throw new Error(text || 'Failed to check eligibility')
  }
  
  return res.json()
}

export async function applySecretGuest(): Promise<ApplicationResponse> {
  const res = await fetch(`${API_BASE}/apply-secret-guest/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', ...authHeader() }
  })
  
  if (!res.ok) {
    const text = await res.text()
    throw new Error(text || 'Failed to apply for secret guest')
  }
  
  return res.json()
}

export async function getHotels() {
  const res = await fetch(`${API_BASE}/hotels/`, {
    headers: { ...authHeader() }
  })
  
  if (!res.ok) throw new Error('Failed to get hotels')
  return res.json()
}