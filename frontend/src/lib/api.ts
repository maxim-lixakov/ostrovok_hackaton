export type LoginRequest = {
  email: string
  password: string
}

export type LoginResponse = {
  access_token: string
  token_type: string
  expires_in: number
}

export type MeResponse = {
  id: number;
  firstName: string;
  lastName: string;
  middleName: string;
  email: string;
  phone: string;
  dateOfBirth: string;
  registrationDate: string;
  secretGuestStatus: string;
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
  (window.location.protocol === 'https:' ? 'https://mtsetl.ru/api/v1' : 'http://localhost:8000/api/v1')

function authHeader() {
  const token = localStorage.getItem('auth_token')
  return token ? { Authorization: `Bearer ${token}` } : {}
}

export async function login(body: LoginRequest): Promise<LoginResponse> {
  console.log('Attempting login to:', `${API_BASE}/auth/login/`)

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
  // Store token for future requests
  localStorage.setItem('auth_token', response.access_token)
  return response
}

export async function me(): Promise<MeResponse> {
  const res = await fetch(`${API_BASE}/profile/`, {
    headers: { ...authHeader() }
  });

  if (!res.ok) {
    let message = res.statusText;
    try {
      const data = await res.json();
      if (data?.detail) message = data.detail;
      else if (data?.message) message = data.message;
    } catch {
      // ignore
    }

    throw new Error(message); // 403, 401 или другие ошибки
  }

  return res.json();
}

export async function getHotels() {
  const res = await fetch(`${API_BASE}/hotels/`, {
    headers: { ...authHeader() }
  })

  if (!res.ok) throw new Error('Failed to get hotels')
  return res.json()
}