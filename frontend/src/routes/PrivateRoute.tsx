import { useEffect, useState } from 'react'
import { Navigate } from 'react-router-dom'
import { isAuthenticated } from '../lib/auth'

// @ts-expect-error - import.meta.env is not recognized by TypeScript without proper Vite types
const AUTH_DISABLED = (import.meta.env.VITE_AUTH_DISABLED === 'true')

export default function PrivateRoute({ children }: { children: React.ReactNode }) {
  const [ok, setOk] = useState<boolean | null>(null)

  useEffect(() => {
    // если авторизация отключена, сразу отдаём контент
    if (AUTH_DISABLED) {
      setOk(true)
      return
    }
    isAuthenticated().then(setOk)
  }, [])

  if (ok === null) return <div className="p-6 text-center">Загрузка…</div>
  return ok ? <>{children}</> : <Navigate to="/signin" replace />
}
