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
    <div className="app-shell bg-surface min-h-screen">
      <div className="mx-auto w-full max-w-md px-4 py-8">
        <div className="space-y-6">
          {/* Header */}
          <div className="text-center space-y-2">
            <div 
              className="inline-flex items-center justify-center w-16 h-16 rounded-2xl mb-4"
              style={{ backgroundColor: 'rgba(172, 239, 129, 0.1)' }}
            >
              <svg 
                className="w-8 h-8" 
                fill="none" 
                stroke="currentColor" 
                viewBox="0 0 24 24"
                style={{ color: 'rgb(25, 72, 196)' }}
              >
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
              </svg>
            </div>
            <h1 
              className="text-3xl font-bold"
              style={{ color: 'rgb(25, 72, 196)' }}
            >
              Островок
            </h1>
            <p 
              className="text-lg"
              style={{ color: 'rgb(60, 100, 200)' }}
            >
              Программа «Секретный гость»
            </p>
          </div>

          {/* Main Card */}
          <Card variant="elevated" className="text-center space-y-6">
            <div className="space-y-4">
              <h2 
                className="text-xl font-semibold"
                style={{ color: 'rgb(25, 72, 196)' }}
              >
                Станьте секретным гостем
              </h2>
              <p 
                className="leading-relaxed"
                style={{ color: 'rgb(60, 100, 200)' }}
              >
                Помогайте улучшать качество отелей и получайте скидки или бесплатное проживание.
              </p>
            </div>
            
            <div className="space-y-4">
              <Button 
                full 
                size="lg"
                onClick={becomeGuest} 
                disabled={loading}
                className="text-base font-semibold"
                style={{
                  backgroundColor: 'rgb(172, 239, 129)',
                  color: 'rgb(25, 72, 196)',
                  border: '2px solid rgb(25, 72, 196)'
                }}
              >
                {loading ? 'Проверяем...' : 'Стать секретным гостем'}
              </Button>
              
              <div 
                className="flex items-center justify-center space-x-4 text-sm"
                style={{ color: 'rgb(100, 130, 220)' }}
              >
                <div className="flex items-center space-x-1">
                  <svg 
                    className="w-4 h-4" 
                    fill="currentColor" 
                    viewBox="0 0 20 20"
                    style={{ color: 'rgb(25, 72, 196)' }}
                  >
                    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                  </svg>
                  <span>Бесплатно</span>
                </div>
                <div className="flex items-center space-x-1">
                  <svg 
                    className="w-4 h-4" 
                    fill="currentColor" 
                    viewBox="0 0 20 20"
                    style={{ color: 'rgb(25, 72, 196)' }}
                  >
                    <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
                  </svg>
                  <span>Безопасно</span>
                </div>
              </div>
            </div>
          </Card>
        </div>
      </div>
    </div>
  )
}
