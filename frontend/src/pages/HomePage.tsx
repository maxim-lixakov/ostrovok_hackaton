import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Card } from '../components/Card'
import { checkEligibility } from '../lib/api'

export default function HomePage() {
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)

  async function becomeGuest() {
    setLoading(true)
    try {
      const response = await checkEligibility()
      if (response.eligible) {
        navigate('/secret-guest')
      } else {
        navigate('/low-rating-guest', { 
          state: { 
            reasons: response.reasons,
            message: response.message 
          } 
        })
      }
    } catch (error) {
      console.error('Error checking eligibility:', error)
      alert('Ошибка при проверке. Попробуйте позже.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-shell px-4 py-6">
      <div className="mx-auto w-full max-w-md space-y-4">
        <div className="text-center">
          <h1 className="text-2xl font-semibold text-slate-900">Островок</h1>
          <p className="text-slate-600">Программа «Секретный гость»</p>
        </div>
        <Card className="text-center space-y-3">
          <p className="text-slate-700">
            Помогайте улучшать качество отелей и получайте скидки или бесплатное проживание.
          </p>
          <Button full onClick={becomeGuest} disabled={loading}>
            {loading ? 'Проверяем...' : 'Стать секретным гостем'}
          </Button>
        </Card>
      </div>
    </div>
  )
}
