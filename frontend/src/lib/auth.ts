import { me } from './api'

// @ts-expect-error - import.meta.env is not recognized by TypeScript without proper Vite types
const AUTH_DISABLED = (import.meta.env.VITE_AUTH_DISABLED === 'true')

/**
 * Возвращает true, если:
 *  - авторизация отключена через VITE_AUTH_DISABLED=true
 *  - либо в localStorage есть валидный токен, подтверждённый /auth/me
 */
export async function isAuthenticated(): Promise<boolean> {
  if (AUTH_DISABLED) return true

  const token = localStorage.getItem('auth_token')
  if (!token) return false
  try {
    await me()
    return true
  } catch {
    localStorage.removeItem('auth_token')
    return false
  }
}

/** Устанавливает технический токен для dev-режима (когда auth отключена). */
export function setDevBypassToken() {
  localStorage.setItem('auth_token', 'dev-bypass-token')
}

export function setToken(token: string) {
  localStorage.setItem('auth_token', token)
}

export function logout() {
  localStorage.removeItem('auth_token')
  // даже при отключённой авторизации оставим поведение одинаковым
  window.location.href = '/signin'
}
