import React, { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Input } from '../components/Input'
import { Card } from '../components/Card'
import { login } from '../lib/api'
import { setDevBypassToken, setToken } from '../lib/auth'
import { me } from '../lib/api'

// @ts-expect-error - import.meta.env is not recognized by TypeScript without proper Vite types
const AUTH_DISABLED = (import.meta.env.VITE_AUTH_DISABLED === 'true')

export default function SignInPage() {
  const nav = useNavigate()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  // Если авторизация отключена, можно сразу пустить на главную (по желанию)
  useEffect(() => {
    if (AUTH_DISABLED) {
      // ставим тех. токен, чтобы остальные части приложения, ожидающие его, не падали
      setDevBypassToken()
    }
  }, [])

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault()
    setError(null)
    setLoading(true)
    try {
      if (AUTH_DISABLED) {
        setDevBypassToken()
        nav('/', { replace: true })
        return
      }

      const response = await login({ email, password })
      setToken(response.access_token)

      try {
        await me()
        nav('/secret-guest', { replace: true })
      } catch (err: unknown) {
        const message = (err as Error).message.toLowerCase()
        if (message.includes('forbidden')) {
          nav('/low-rating-guest', { state: { reasons: [], message: 'Forbidden' } })
        } else {
          setError(message)
        }
      }
    } catch (err: unknown) {
      setError((err as Error)?.message || 'Ошибка авторизации')
    } finally {
      setLoading(false)
    }
  }


  return (
    <div className="app-shell bg-surface min-h-screen flex items-center justify-center px-4 py-8">
      <div className="w-full max-w-md space-y-6">
        <div className="text-center space-y-2">
          <div className="inline-flex items-center justify-center w-16 h-16 bg-brand/10 rounded-2xl mb-4">
            <svg className="w-8 h-8 text-brand" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
            </svg>
          </div>
          <h1 className="text-3xl font-bold text-text-primary">Островок</h1>
          <p className="text-text-secondary text-lg">Вход в программу «Секретный гость»</p>
        </div>

        <Card variant="elevated" className="space-y-6">
          {AUTH_DISABLED && (
            <div className="bg-brand/5 border border-brand/20 rounded-xl px-4 py-3 text-sm text-brand">
              <div className="flex items-center">
                <svg className="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd" />
                </svg>
                Dev-режим: авторизация отключена, будет принят любой пользователь.
              </div>
            </div>
          )}

          <form onSubmit={onSubmit} className="space-y-6">
            <div className="space-y-4">
              <Input
                type="email"
                inputMode="email"
                autoComplete="email"
                placeholder="you@example.com"
                label="Email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
              <Input
                type="password"
                autoComplete="current-password"
                placeholder="••••••••"
                label="Пароль"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
            </div>

            {error && (
              <div className="bg-red-50 border border-red-200 rounded-xl px-4 py-3 text-sm text-red-700 flex items-center">
                <svg className="w-4 h-4 mr-2" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                </svg>
                {error}
              </div>
            )}

            <Button full size="lg" type="submit" disabled={loading} className="text-base font-semibold">
              {loading ? 'Входим…' : AUTH_DISABLED ? 'Войти (авторизация отключена)' : 'Войти'}
            </Button>
          </form>
        </Card>

        <div className="text-center">
          <p className="text-sm text-text-muted">
            Если у вас нет аккаунта — зарегистрируйтесь в приложении Островка.
          </p>
        </div>
      </div>
    </div>
  )
}
