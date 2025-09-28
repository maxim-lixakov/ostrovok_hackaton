import { useState, useEffect } from 'react'
import { useNavigate, useParams } from 'react-router-dom'
import { Button } from '../components/Button'
import { Card } from '../components/Card'

// Use environment variable or detect if we're in production
const API_BASE = import.meta.env.VITE_API_BASE_URL || 
  (window.location.protocol === 'https:' ? 'https://mtsetl.ru/api' : 'http://localhost:8000/api')

function authHeader() {
  const token = localStorage.getItem('auth_token')
  return token ? { Authorization: `Token ${token}` } : {}
}

interface PendingReservation {
  id: number
  hotelName: string
  hotelLocation: string
  checkInDate: string
  checkOutDate: string
  bookingReference: string
  hotelUrl: string
  status: 'pending'
}

export default function PendingReservationPage() {
  const navigate = useNavigate()
  const { id } = useParams<{ id: string }>()
  const [reservation, setReservation] = useState<PendingReservation | null>(null)
  const [loading, setLoading] = useState(false)
  const [checkingIn, setCheckingIn] = useState(false)

  useEffect(() => {
    if (id) {
      fetchReservation(parseInt(id))
    }
  }, [id])

  const fetchReservation = async (reservationId: number) => {
    try {
      setLoading(true)
      const response = await fetch(`${API_BASE}/reservation/${reservationId}/`, {
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to fetch reservation')
      }
      const data = await response.json()
      setReservation(data)
    } catch (error) {
      console.error('Error fetching reservation:', error)
      // Fallback data
      setReservation({
        id: reservationId,
        hotelName: 'Отель Москва Центр',
        hotelLocation: 'Москва, Россия',
        checkInDate: '2024-10-15',
        checkOutDate: '2024-10-17',
        bookingReference: 'RES_1_123',
        hotelUrl: 'https://ostrovok.ru/hotel/moscow-center/',
        status: 'pending'
      })
    } finally {
      setLoading(false)
    }
  }

  const handleCheckIn = async () => {
    try {
      setCheckingIn(true)
      const response = await fetch(`${API_BASE}/reservation/${id}/check-in/`, {
        method: 'POST',
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to check in')
      }
      
      const data = await response.json()
      console.log('Check-in successful:', data)
      
      // Redirect to ongoing reservation page
      navigate(`/ongoing-reservation/${id}`)
      
    } catch (error) {
      console.error('Error checking in:', error)
      alert('Ошибка при заселении')
    } finally {
      setCheckingIn(false)
    }
  }

  const handleGoBack = () => {
    navigate('/secret-guest')
  }

  const formatDate = (dateString: string) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('ru-RU', {
      day: '2-digit',
      month: '2-digit',
      year: 'numeric'
    })
  }

  if (loading) {
    return (
      <div className="app-shell bg-surface min-h-screen">
        <div className="mx-auto w-full max-w-md px-4 py-8">
          <div className="text-center py-8">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-brand mx-auto"></div>
            <p className="mt-2 text-text-secondary">Загрузка бронирования...</p>
          </div>
        </div>
      </div>
    )
  }

  if (!reservation) {
    return (
      <div className="app-shell bg-surface min-h-screen">
        <div className="mx-auto w-full max-w-md px-4 py-8">
          <div className="text-center py-8">
            <p className="text-text-secondary">Бронирование не найдено</p>
            <Button
              size="md"
              onClick={handleGoBack}
              className="mt-4"
            >
              Вернуться назад
            </Button>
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
            <h1 className="text-3xl font-bold text-text-primary">Ожидание заселения</h1>
            <p className="text-text-secondary text-lg">Ваше бронирование готово к заселению</p>
          </div>

          {/* Reservation Details */}
          <Card variant="elevated" className="space-y-4">
            <div className="text-center">
              <div className="mx-auto w-16 h-16 bg-yellow-100 rounded-full flex items-center justify-center mb-4">
                <svg className="w-8 h-8 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              </div>
              <h2 className="text-xl font-semibold text-text-primary mb-2">
                {reservation.hotelName}
              </h2>
              <p className="text-text-secondary mb-4">
                {reservation.hotelLocation}
              </p>
            </div>

            <div className="space-y-3">
              <div className="flex justify-between">
                <span className="text-text-secondary">Заезд:</span>
                <span className="text-text-primary font-medium">
                  {formatDate(reservation.checkInDate)}
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-text-secondary">Выезд:</span>
                <span className="text-text-primary font-medium">
                  {formatDate(reservation.checkOutDate)}
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-text-secondary">Номер брони:</span>
                <span className="text-text-primary font-medium">
                  {reservation.bookingReference}
                </span>
              </div>
            </div>

            <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
              <div className="flex items-center mb-2">
                <svg className="w-5 h-5 text-yellow-600 mr-2" fill="currentColor" viewBox="0 0 20 20">
                  <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
                </svg>
                <span className="text-yellow-800 font-medium text-sm">Ожидание заселения</span>
              </div>
              <p className="text-yellow-700 text-sm">
                Дождитесь времени заселения и нажмите &quot;Я заехал&quot; для начала проверки.
              </p>
            </div>

            <div className="flex space-x-3">
              <Button
                variant="outline"
                size="md"
                onClick={() => window.open(reservation.hotelUrl, '_blank')}
                className="flex-1"
              >
                Подробнее об отеле
              </Button>
              <Button
                size="md"
                onClick={handleCheckIn}
                disabled={checkingIn}
                className="flex-1"
              >
                {checkingIn ? 'Заселяюсь...' : 'Я заехал'}
              </Button>
            </div>
          </Card>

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
