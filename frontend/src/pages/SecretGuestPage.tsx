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
      <div className="app-shell bg-surface min-h-screen">
        <div className="mx-auto w-full max-w-md px-4 py-8">
          <div className="space-y-6">
            <div className="text-center space-y-2">
              <h1 className="text-3xl font-bold text-text-primary">Островок</h1>
              <p className="text-text-secondary text-lg">Программа «Секретный гость»</p>
            </div>
            
            <Card variant="elevated" className="text-center space-y-6">
              <div className="mx-auto w-20 h-20 bg-brand/10 rounded-2xl flex items-center justify-center">
                <svg className="w-10 h-10 text-brand" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
              </div>
              
              <div className="space-y-3">
                <h2 className="text-2xl font-bold text-text-primary">
                  Заявка подана!
                </h2>
                <p className="text-text-secondary leading-relaxed">
                  Мы рассмотрим вашу заявку и свяжемся с вами в ближайшее время.
                </p>
              </div>
              
              <Button full size="lg" onClick={handleGoBack}>
                Вернуться на главную
              </Button>
            </Card>
          </div>
        </div>
      </div>
    )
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
              <div className="mx-auto w-20 h-20 bg-brand/10 rounded-2xl flex items-center justify-center">
                <svg className="w-10 h-10 text-brand" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              
              <div className="space-y-3">
                <h2 className="text-2xl font-bold text-text-primary">
                  Добро пожаловать!
                </h2>
                <p className="text-text-secondary leading-relaxed">
                  Вы подходите для участия в программе «Секретный гость». 
                  Подайте заявку, чтобы начать получать приглашения на проверку отелей.
                </p>
              </div>
            </div>

            <div className="bg-brand/5 border border-brand/20 rounded-xl p-6">
              <h3 className="font-semibold text-brand mb-4 flex items-center">
                <svg className="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                </svg>
                Что вас ждет:
              </h3>
              <ul className="space-y-3">
                {[
                  'Бесплатное или со скидкой проживание',
                  'Проверка качества отелей',
                  'Помощь в улучшении сервиса',
                  'Бонусы за качественные отзывы'
                ].map((item, index) => (
                  <li key={index} className="flex items-start text-sm text-text-secondary">
                    <span className="w-1.5 h-1.5 bg-brand rounded-full mt-2 mr-3 flex-shrink-0"></span>
                    {item}
                  </li>
                ))}
              </ul>
            </div>

            <div className="space-y-4">
              <Button 
                full 
                size="lg"
                onClick={handleApply} 
                disabled={loading}
                className="text-base font-semibold"
              >
                {loading ? 'Подаем заявку...' : 'Подать заявку'}
              </Button>
              
              {/* Navigation buttons */}
              <div className="grid grid-cols-2 gap-3">
                <Button 
                  variant="outline" 
                  size="md"
                  onClick={() => navigate('/hotel-selection')}
                  className="text-sm"
                >
                  Выбор отеля
                </Button>
                <Button 
                  variant="outline" 
                  size="md"
                  onClick={() => navigate('/visit-history')}
                  className="text-sm"
                >
                  История посещений
                </Button>
              </div>
              
              <Button 
                variant="outline" 
                size="md"
                onClick={() => navigate('/profile')}
                className="w-full"
              >
                Профиль
              </Button>
            </div>
          </Card>
        </div>
      </div>
    </div>
  )
}
