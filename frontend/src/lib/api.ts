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

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api'
// @ts-expect-error - import.meta.env is not recognized by TypeScript without proper Vite types
const AUTH_DISABLED = (import.meta.env.VITE_AUTH_DISABLED === 'true')

function authHeader() {
  if (AUTH_DISABLED) {
    return {} // No auth headers needed when auth is disabled
  }
  const token = localStorage.getItem('auth_token')
  return token ? { Authorization: `Bearer ${token}` } : {}
}

export async function login(body: LoginRequest): Promise<LoginResponse> {
  const res = await fetch(`${API_BASE}/auth/login/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body)
  })
  
  if (!res.ok) {
    const text = await res.text()
    throw new Error(text || 'Login failed')
  }
  
  return res.json()
}

export async function me(): Promise<MeResponse> {
  if (AUTH_DISABLED) {
    // Return mock user data when auth is disabled
    return {
      user: {
        id: 1,
        email: 'demo@ostrovok.ru',
        first_name: 'Demo',
        last_name: 'User'
      },
      profile: {
        ostrovok_rating: 4.8,
        booking_count: 25,
        is_secret_guest: true
      }
    }
  }
  
  const res = await fetch(`${API_BASE}/auth/me/`, {
    headers: { ...authHeader() }
  })
  
  if (!res.ok) throw new Error('Unauthorized')
  return res.json()
}

export async function checkEligibility(): Promise<EligibilityResponse> {
  if (AUTH_DISABLED) {
    // Return mock eligibility response when auth is disabled
    return {
      eligible: true,
      message: 'Вы подходите для участия в программе "Секретный гость"!'
    }
  }
  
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
  if (AUTH_DISABLED) {
    // Return mock application response when auth is disabled
    return {
      message: 'Заявка успешно подана',
      application_id: 1
    }
  }
  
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
  if (AUTH_DISABLED) {
    // Return mock hotels data when auth is disabled
    return [
      {
        id: 1,
        name: 'Отель "Москва"',
        city: 'Москва',
        country: 'Россия',
        description: 'Прекрасный отель в центре Москвы',
        needs_inspection: true
      },
      {
        id: 2,
        name: 'Гранд Отель Европа',
        city: 'Санкт-Петербург',
        country: 'Россия',
        description: 'Роскошный отель на Невском проспекте',
        needs_inspection: true
      }
    ]
  }
  
  const res = await fetch(`${API_BASE}/hotels/`, {
    headers: { ...authHeader() }
  })
  
  if (!res.ok) throw new Error('Failed to get hotels')
  return res.json()
}