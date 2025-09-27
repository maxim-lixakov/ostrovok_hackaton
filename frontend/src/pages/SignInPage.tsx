import React, { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Input } from '../components/Input'
import { Card } from '../components/Card'
import { login } from '../lib/api'
import { setDevBypassToken, setToken } from '../lib/auth'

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
      // Хардкод админа для локальной демки
      if (email === 'admin@ostrovok.ru' && password === 'admin') {
        setToken('admin-dev-token')
        nav('/', { replace: true })
        return
      }

      // Если авторизация отключена — пропускаем любого пользователя
      if (AUTH_DISABLED) {
        setDevBypassToken()
        nav('/', { replace: true })
        return
      }

      // Обычный сценарий авторизации через Django
      const { token } = await login({ email, password })
      setToken(token)
      nav('/', { replace: true })
    } catch (err: unknown) {
      setError((err as Error)?.message || 'Ошибка авторизации')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-shell flex items-center justify-center px-4">
      <div className="w-full max-w-md">
        <div className="mb-6 text-center">
          <h1 className="text-2xl font-semibold text-slate-900">Островок</h1>
          <p className="text-slate-600">Вход в программу «Секретный гость»</p>
        </div>
        <Card>
          {AUTH_DISABLED && (
            <div className="mb-4 rounded-xl2 bg-brand/5 px-3 py-2 text-sm text-slate-700">
              Dev-режим: авторизация отключена, будет принят любой пользователь.
            </div>
          )}
          <form onSubmit={onSubmit} className="space-y-4">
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
            {error && <div className="text-sm text-red-600">{error}</div>}
            <Button full type="submit" disabled={loading}>
              {loading ? 'Входим…' : AUTH_DISABLED ? 'Войти (авторизация отключена)' : 'Войти'}
            </Button>
          </form>
        </Card>
        <p className="mt-4 text-center text-xs text-slate-500">
          Если у вас нет аккаунта — зарегистрируйтесь в приложении Островка.
        </p>
      </div>
    </div>
  )
}
