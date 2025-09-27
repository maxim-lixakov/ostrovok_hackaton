import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Card } from '../components/Card'
import { applySecretGuest } from '../lib/api'

export default function SecretGuestPage() {
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [applied, setApplied] = useState(false)

  const handleApply = async () => {
    setLoading(true)
    try {
      await applySecretGuest()
      setApplied(true)
    } catch (error) {
      console.error('Error applying:', error)
      alert('Ошибка при подаче заявки. Попробуйте позже.')
    } finally {
      setLoading(false)
    }
  }

  const handleGoBack = () => {
    navigate('/')
  }

  if (applied) {
    return (
      <div className="app-shell px-4 py-6">
        <div className="mx-auto w-full max-w-md space-y-4">
          <div className="text-center">
            <h1 className="text-2xl font-semibold text-slate-900">Островок</h1>
            <p className="text-slate-600">Программа «Секретный гость»</p>
          </div>
          
          <Card className="text-center space-y-4">
            <div className="mx-auto w-16 h-16 bg-green-100 rounded-full flex items-center justify-center">
              <svg className="w-8 h-8 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
            </div>
            <h2 className="text-lg font-semibold text-slate-900">
              Заявка подана!
            </h2>
            <p className="text-slate-600 text-sm">
              Мы рассмотрим вашу заявку и свяжемся с вами в ближайшее время.
            </p>
            <Button full onClick={handleGoBack}>
              Вернуться на главную
            </Button>
          </Card>
        </div>
      </div>
    )
  }

  return (
    <div className="app-shell px-4 py-6">
      <div className="mx-auto w-full max-w-md space-y-4">
        <div className="text-center">
          <h1 className="text-2xl font-semibold text-slate-900">Островок</h1>
          <p className="text-slate-600">Программа «Секретный гость»</p>
        </div>
        
        <Card className="space-y-4">
          <div className="text-center">
            <div className="mx-auto w-16 h-16 bg-blue-100 rounded-full flex items-center justify-center mb-4">
              <svg className="w-8 h-8 text-blue-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <h2 className="text-lg font-semibold text-slate-900 mb-2">
              Добро пожаловать!
            </h2>
            <p className="text-slate-600 text-sm mb-4">
              Вы подходите для участия в программе «Секретный гость». 
              Подайте заявку, чтобы начать получать приглашения на проверку отелей.
            </p>
          </div>

          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
            <h3 className="font-medium text-blue-800 mb-2">Что вас ждет:</h3>
            <ul className="space-y-1 text-sm text-blue-700">
              <li>• Бесплатное или со скидкой проживание</li>
              <li>• Проверка качества отелей</li>
              <li>• Помощь в улучшении сервиса</li>
              <li>• Бонусы за качественные отзывы</li>
            </ul>
          </div>

          <div className="space-y-3">
            <Button full onClick={handleApply} disabled={loading}>
              {loading ? 'Подаем заявку...' : 'Подать заявку'}
            </Button>
            <Button full variant="outline" onClick={handleGoBack}>
              Вернуться на главную
            </Button>
          </div>
        </Card>
      </div>
    </div>
  )
}
