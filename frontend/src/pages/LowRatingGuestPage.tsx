import { useLocation, useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Card } from '../components/Card'

export default function LowRatingGuestPage() {
  const location = useLocation()
  const navigate = useNavigate()
  const { reasons = [] } = location.state || {}

  const handleGoBack = () => {
    navigate('/')
  }


  return (
    <div className="app-shell bg-surface min-h-screen">
      <div className="mx-auto w-full max-w-md px-4 py-8">
        <div className="space-y-6">
          <div className="text-center space-y-2">
            <h1 className="text-3xl font-bold text-text-primary">Островок</h1>
            <p className="text-text-secondary text-lg">Программа «Секретный гость»</p>
          </div>

          <Card variant="elevated" className="space-y-6">
            <div className="text-center space-y-4">
              <div className="mx-auto w-20 h-20 bg-yellow-100 rounded-2xl flex items-center justify-center">
                <svg className="w-10 h-10 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L3.732 16.5c-.77.833.192 2.5 1.732 2.5z" />
                </svg>
              </div>

              <div className="space-y-3">
                <h2 className="text-2xl font-bold text-text-primary">
                  Пока не подходите
                </h2>
                <p className="text-text-secondary leading-relaxed">
                  К сожалению, вы пока не подходите для участия в программе. Завершите как минимум 5 бронирований.
                </p>
              </div>
            </div>

            {reasons.length > 0 && (
              <div className="bg-yellow-50 border border-yellow-200 rounded-xl p-6">
                <h3 className="font-semibold text-yellow-800 mb-4 flex items-center">
                  <svg className="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                    <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                  </svg>
                  Что нужно исправить:
                </h3>
                <ul className="space-y-3">
                  {reasons.map((reason: string, index: number) => (
                    <li key={index} className="flex items-start text-sm text-yellow-700">
                      <span className="w-1.5 h-1.5 bg-yellow-500 rounded-full mt-2 mr-3 flex-shrink-0"></span>
                      {reason}
                    </li>
                  ))}
                </ul>
              </div>
            )}

            <div className="text-center">
              <div className="space-y-3">
                <Button variant="outline" size="md" onClick={handleGoBack}>
                  Вернуться на главную
                </Button>
              </div>
            </div>
          </Card>

          <div className="text-center">
            <p className="text-sm text-text-muted">
              Попробуйте снова после улучшения профиля
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
