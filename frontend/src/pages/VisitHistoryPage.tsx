import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { Card } from '../components/Card'

// Use environment variable or detect if we're in production
const API_BASE = import.meta.env.VITE_API_BASE_URL || 
  (window.location.protocol === 'https:' ? 'https://mtsetl.ru/api' : 'http://localhost:8000/api')

function authHeader() {
  const token = localStorage.getItem('auth_token')
  return token ? { Authorization: `Token ${token}` } : {}
}

interface VisitHistoryItem {
  id: number
  hotelName: string
  hotelLocation: string
  visitDate: string
  visitPeriod: string
  averageRating: number
  reviewCount: number
  status: 'completed' | 'pending' | 'in_progress'
  estimationUrl: string
}

export default function VisitHistoryPage() {
  const navigate = useNavigate()
  const [visitHistory, setVisitHistory] = useState<VisitHistoryItem[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchVisitHistory()
  }, [])

  const fetchVisitHistory = async () => {
    try {
      setLoading(true)
      
      const response = await fetch(`${API_BASE}/visit-history/`, {
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to fetch visit history')
      }
      const data = await response.json()
      console.log('Visit history data:', data)
      setVisitHistory(data)
      
    } catch (error) {
      console.error('Error fetching visit history:', error)
      // Fallback data for development/testing
      setVisitHistory([
        {
          id: 1,
          hotelName: "Отель Москва",
          hotelLocation: "Москва, Россия",
          visitDate: "15.09.2024",
          visitPeriod: "15-17 сентября 2024",
          averageRating: 4.2,
          reviewCount: 15,
          status: 'completed',
          estimationUrl: '/estimation/1'
        },
        {
          id: 2,
          hotelName: "Гранд Отель Европа",
          hotelLocation: "Санкт-Петербург, Россия",
          visitDate: "08.09.2024",
          visitPeriod: "8-10 сентября 2024",
          averageRating: 4.7,
          reviewCount: 8,
          status: 'completed',
          estimationUrl: '/estimation/2'
        },
        {
          id: 3,
          hotelName: "Бизнес Отель Центр",
          hotelLocation: "Екатеринбург, Россия",
          visitDate: "01.09.2024",
          visitPeriod: "1-3 сентября 2024",
          averageRating: 3.8,
          reviewCount: 12,
          status: 'completed',
          estimationUrl: '/estimation/3'
        }
      ])
    } finally {
      setLoading(false)
    }
  }

  const handleGoBack = () => {
    navigate('/secret-guest')
  }

  const handleHotelClick = (estimationUrl: string) => {
    navigate(estimationUrl)
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-800'
      case 'pending':
        return 'bg-yellow-100 text-yellow-800'
      case 'in_progress':
        return 'bg-blue-100 text-blue-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  const getStatusText = (status: string) => {
    switch (status) {
      case 'completed':
        return 'Завершено'
      case 'pending':
        return 'Ожидает'
      case 'in_progress':
        return 'В процессе'
      default:
        return 'Неизвестно'
    }
  }

  if (loading) {
    return (
      <div className="app-shell bg-surface min-h-screen">
        <div className="mx-auto w-full max-w-md px-4 py-8">
          <div className="text-center">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-brand mx-auto"></div>
            <p className="mt-2 text-text-secondary">Загрузка...</p>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="app-shell bg-surface min-h-screen">
      <div className="mx-auto w-full max-w-md px-4 py-8">
        <div className="space-y-6">
          {/* Header */}
          <div className="text-center space-y-2">
            <h1 className="text-3xl font-bold text-text-primary">История посещений</h1>
            <p className="text-text-secondary text-lg">Ваши проверки отелей как секретный гость</p>
          </div>

          {/* Visit History List */}
          {visitHistory.length > 0 ? (
            <div className="space-y-4">
              {visitHistory.map((visit) => (
                <Card 
                  key={visit.id} 
                  variant="elevated" 
                  className="cursor-pointer hover:shadow-ostrovok-lg transition-all duration-200"
                  onClick={() => handleHotelClick(visit.estimationUrl)}
                >
                  <div className="space-y-4">
                    {/* Hotel Header */}
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <h3 className="text-lg font-semibold text-text-primary mb-1">
                          {visit.hotelName}
                        </h3>
                        <p className="text-sm text-text-secondary mb-2">
                          {visit.hotelLocation}
                        </p>
                      </div>
                      <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(visit.status)}`}>
                        {getStatusText(visit.status)}
                      </span>
                    </div>

                    {/* Visit Details */}
                    <div className="space-y-2">
                      <div className="flex items-center justify-between text-sm">
                        <span className="text-text-secondary">Период посещения:</span>
                        <span className="text-text-primary font-medium">{visit.visitPeriod}</span>
                      </div>
                      
                      <div className="flex items-center justify-between text-sm">
                        <span className="text-text-secondary">Дата:</span>
                        <span className="text-text-primary font-medium">{visit.visitDate}</span>
                      </div>
                    </div>

                    {/* Rating */}
                    <div className="flex items-center justify-between">
                      <div className="flex items-center space-x-2">
                        <div className="flex items-center">
                          {[...Array(5)].map((_, i) => (
                            <svg
                              key={i}
                              className={`w-4 h-4 ${
                                i < Math.floor(visit.averageRating)
                                  ? 'text-yellow-400'
                                  : 'text-gray-300'
                              }`}
                              fill="currentColor"
                              viewBox="0 0 20 20"
                            >
                              <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
                            </svg>
                          ))}
                        </div>
                        <span className="text-sm font-medium text-text-primary">
                          {visit.averageRating}
                        </span>
                        <span className="text-xs text-text-secondary">
                          ({visit.reviewCount} отзывов)
                        </span>
                      </div>
                    </div>

                    {/* Click indicator */}
                    <div className="flex items-center justify-end text-xs text-text-secondary">
                      <span>Нажмите для просмотра деталей →</span>
                    </div>
                  </div>
                </Card>
              ))}
            </div>
          ) : (
            <Card variant="elevated" className="text-center py-8">
              <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
                </svg>
              </div>
              <p className="text-text-secondary">У вас пока нет посещений</p>
            </Card>
          )}

          {/* Back Button */}
          <Button 
            variant="outline" 
            size="md"
            onClick={handleGoBack}
            className="w-full"
          >
            Вернуться назад
          </Button>
        </div>
      </div>
    </div>
  )
}
