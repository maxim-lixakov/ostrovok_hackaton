import { useLocation, useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Card } from '../components/Card'

export default function LowRatingGuestPage() {
  const location = useLocation()
  const navigate = useNavigate()
  const { reasons = [], message = '' } = location.state || {}

  const handleGoBack = () => {
    navigate('/')
  }

  const handleCompleteProfile = () => {
    // In a real app, this would redirect to profile completion
    alert('Переход к заполнению профиля (в разработке)')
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
            <div className="mx-auto w-16 h-16 bg-yellow-100 rounded-full flex items-center justify-center mb-4">
              <svg className="w-8 h-8 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-2.5L13.732 4c-.77-.833-1.964-.833-2.732 0L3.732 16.5c-.77.833.192 2.5 1.732 2.5z" />
              </svg>
            </div>
            <h2 className="text-lg font-semibold text-slate-900 mb-2">
              Пока не подходите
            </h2>
            <p className="text-slate-600 text-sm">
              {message || 'К сожалению, вы пока не подходите для участия в программе'}
            </p>
          </div>

          {reasons.length > 0 && (
            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
              <h3 className="font-medium text-yellow-800 mb-2">Что нужно исправить:</h3>
              <ul className="space-y-2">
                {reasons.map((reason: string, index: number) => (
                  <li key={index} className="flex items-start text-sm text-yellow-700">
                    <span className="w-1.5 h-1.5 bg-yellow-500 rounded-full mt-2 mr-2 flex-shrink-0"></span>
                    {reason}
                  </li>
                ))}
              </ul>
            </div>
          )}

          <div className="space-y-3">
            <Button full onClick={handleCompleteProfile}>
              Заполнить профиль
            </Button>
            <Button full variant="outline" onClick={handleGoBack}>
              Вернуться на главную
            </Button>
          </div>
        </Card>

        <div className="text-center text-xs text-slate-500">
          <p>Попробуйте снова после улучшения профиля</p>
        </div>
      </div>
    </div>
  )
}
