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

interface ActiveBooking {
  id: number
  hotelName: string
  hotelLocation: string
  checkInDate: string
  checkOutDate: string
  status: 'confirmed' | 'pending' | 'cancelled'
  bookingReference: string
  reservationUrl: string
}

export default function ActiveBookingsPage() {
  const navigate = useNavigate()
  const [bookings, setBookings] = useState<ActiveBooking[]>([])
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchActiveBookings()
  }, [])

  const fetchActiveBookings = async () => {
    try {
      setLoading(true)
      const response = await fetch(`${API_BASE}/active-bookings/`, {
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to fetch active bookings')
      }
      const data = await response.json()
      setBookings(data)
    } catch (error) {
      console.error('Error fetching active bookings:', error)
      // Fallback data
      setBookings([
        {
          id: 1,
          hotelName: 'Отель Москва Центр',
          hotelLocation: 'Москва, Россия',
          checkInDate: '2024-10-15',
          checkOutDate: '2024-10-17',
          status: 'confirmed',
          bookingReference: 'RES_1_123',
          reservationUrl: 'https://ostrovok.ru/booking/123'
        },
        {
          id: 2,
          hotelName: 'Гранд Отель Европа',
          hotelLocation: 'Санкт-Петербург, Россия',
          checkInDate: '2024-10-20',
          checkOutDate: '2024-10-22',
          status: 'pending',
          bookingReference: 'RES_2_124',
          reservationUrl: 'https://ostrovok.ru/booking/124'
        }
      ])
    } finally {
      setLoading(false)
    }
  }

  const handleGoBack = () => {
    navigate('/secret-guest')
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'confirmed':
        return 'text-green-600 bg-green-100'
      case 'pending':
        return 'text-yellow-600 bg-yellow-100'
      case 'cancelled':
        return 'text-red-600 bg-red-100'
      default:
        return 'text-gray-600 bg-gray-100'
    }
  }

  const getStatusText = (status: string) => {
    switch (status) {
      case 'confirmed':
        return 'Подтверждено'
      case 'pending':
        return 'Ожидает подтверждения'
      case 'cancelled':
        return 'Отменено'
      default:
        return 'Неизвестно'
    }
  }

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('ru-RU', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  return (
    <div className="app-shell bg-surface min-h-screen">
      <div className="mx-auto w-full max-w-md px-4 py-8">
        <div className="space-y-6">
          {/* Header */}
          <div className="text-center space-y-2">
            <h1 className="text-3xl font-bold text-text-primary">Активные бронирования</h1>
            <p className="text-text-secondary text-lg">Ваши текущие бронирования для проверки</p>
          </div>

          {/* Bookings List */}
          {loading ? (
            <div className="text-center py-8">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-brand mx-auto"></div>
              <p className="mt-2 text-text-secondary">Загрузка бронирований...</p>
            </div>
          ) : bookings.length > 0 ? (
            <div className="space-y-4">
              {bookings.map((booking) => (
                <Card key={booking.id} variant="elevated" className="space-y-4">
                  <div className="flex items-start justify-between">
                    <div className="flex-1">
                      <h3 className="text-lg font-semibold text-text-primary mb-1">
                        {booking.hotelName}
                      </h3>
                      <p className="text-sm text-text-secondary mb-2">
                        {booking.hotelLocation}
                      </p>
                    </div>
                    <span className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(booking.status)}`}>
                      {getStatusText(booking.status)}
                    </span>
                  </div>
                  
                  <div className="space-y-2">
                    <div className="flex justify-between text-sm">
                      <span className="text-text-secondary">Заезд:</span>
                      <span className="text-text-primary font-medium">
                        {formatDate(booking.checkInDate)}
                      </span>
                    </div>
                    <div className="flex justify-between text-sm">
                      <span className="text-text-secondary">Выезд:</span>
                      <span className="text-text-primary font-medium">
                        {formatDate(booking.checkOutDate)}
                      </span>
                    </div>
                    <div className="flex justify-between text-sm">
                      <span className="text-text-secondary">Номер брони:</span>
                      <span className="text-text-primary font-medium">
                        {booking.bookingReference}
                      </span>
                    </div>
                  </div>
                  
                  <div className="flex space-x-3">
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => window.open(booking.reservationUrl, '_blank')}
                      className="flex-1"
                    >
                      Подробнее
                    </Button>
                    <Button
                      size="sm"
                      onClick={() => {
                        if (booking.status === 'confirmed') {
                          navigate(`/pending-reservation/${booking.id}`)
                        } else if (booking.status === 'pending') {
                          navigate(`/ongoing-reservation/${booking.id}`)
                        }
                      }}
                      disabled={booking.status === 'cancelled'}
                      className="flex-1"
                    >
                      {booking.status === 'confirmed' ? 'Начать проверку' : 'Продолжить оценку'}
                    </Button>
                  </div>
                </Card>
              ))}
            </div>
          ) : (
            <Card variant="elevated" className="text-center py-8">
              <div className="mx-auto w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mb-4">
                <svg className="w-8 h-8 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <h3 className="text-lg font-semibold text-text-primary mb-2">
                Нет активных бронирований
              </h3>
              <p className="text-text-secondary mb-4">
                У вас пока нет активных бронирований для проверки.
              </p>
              <Button
                size="md"
                onClick={() => navigate('/hotel-selection')}
                className="w-full"
              >
                Выбрать отель
              </Button>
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
