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

interface Country {
  id: number
  name: string
  code: string
}

interface City {
  id: number
  name: string
  countryId: number
}

interface Hotel {
  id: number
  name: string
  averageRating: number
  city: string
  country: string
  hotelUrl: string
}

export default function HotelSelectionPage() {
  const navigate = useNavigate()
  const [countries, setCountries] = useState<Country[]>([])
  const [cities, setCities] = useState<City[]>([])
  const [hotels, setHotels] = useState<Hotel[]>([])
  const [selectedCountry, setSelectedCountry] = useState<Country | null>(null)
  const [selectedCity, setSelectedCity] = useState<City | null>(null)
  const [loading, setLoading] = useState(false)
  const [hotelsLoading, setHotelsLoading] = useState(false)
  const [page, setPage] = useState(1)
  const [hasMore, setHasMore] = useState(true)
  const [reserving, setReserving] = useState<number | null>(null)
  const [showConfirmation, setShowConfirmation] = useState(false)
  const [reservedHotel, setReservedHotel] = useState<Hotel | null>(null)

  useEffect(() => {
    fetchCountries()
  }, [])

  useEffect(() => {
    if (selectedCountry) {
      fetchCities(selectedCountry.id)
    } else {
      setCities([])
      setSelectedCity(null)
    }
  }, [selectedCountry])

  useEffect(() => {
    if (selectedCountry && selectedCity) {
      setHotels([])
      setPage(1)
      setHasMore(true)
      fetchHotels(selectedCountry.name, selectedCity.name, 1)
    }
  }, [selectedCountry, selectedCity])

  const fetchCountries = async () => {
    try {
      setLoading(true)
      const response = await fetch(`${API_BASE}/countries/`, {
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to fetch countries')
      }
      const data = await response.json()
      setCountries(data)
    } catch (error) {
      console.error('Error fetching countries:', error)
      // Fallback data
      setCountries([
        { id: 1, name: 'Россия', code: 'RU' },
        { id: 2, name: 'Украина', code: 'UA' },
        { id: 3, name: 'Беларусь', code: 'BY' },
        { id: 4, name: 'Казахстан', code: 'KZ' },
        { id: 5, name: 'Турция', code: 'TR' },
        { id: 6, name: 'Египет', code: 'EG' },
        { id: 7, name: 'ОАЭ', code: 'AE' },
        { id: 8, name: 'Таиланд', code: 'TH' },
        { id: 9, name: 'Испания', code: 'ES' },
        { id: 10, name: 'Италия', code: 'IT' }
      ])
    } finally {
      setLoading(false)
    }
  }

  const fetchCities = async (countryId: number) => {
    try {
      setLoading(true)
      const response = await fetch(`${API_BASE}/cities/?country_id=${countryId}`, {
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to fetch cities')
      }
      const data = await response.json()
      setCities(data)
    } catch (error) {
      console.error('Error fetching cities:', error)
      // Fallback data based on country
      const fallbackCities: { [key: number]: City[] } = {
        1: [ // Россия
          { id: 1, name: 'Москва', countryId: 1 },
          { id: 2, name: 'Санкт-Петербург', countryId: 1 },
          { id: 3, name: 'Екатеринбург', countryId: 1 },
          { id: 4, name: 'Новосибирск', countryId: 1 },
          { id: 5, name: 'Казань', countryId: 1 }
        ],
        2: [ // Украина
          { id: 6, name: 'Киев', countryId: 2 },
          { id: 7, name: 'Харьков', countryId: 2 },
          { id: 8, name: 'Одесса', countryId: 2 }
        ],
        3: [ // Беларусь
          { id: 9, name: 'Минск', countryId: 3 },
          { id: 10, name: 'Гомель', countryId: 3 }
        ]
      }
      setCities(fallbackCities[countryId] || [])
    } finally {
      setLoading(false)
    }
  }

  const fetchHotels = async (country: string, city: string, pageNum: number) => {
    try {
      setHotelsLoading(true)
      console.log('Fetching hotels for:', { country, city, pageNum })
      const response = await fetch(`${API_BASE}/hotels/?country=${encodeURIComponent(country)}&city=${encodeURIComponent(city)}&page=${pageNum}`, {
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to fetch hotels')
      }
      const data = await response.json()
      console.log('API response:', data)
      
      if (pageNum === 1) {
        setHotels(data.hotels || [])
      } else {
        setHotels(prev => [...(prev || []), ...(data.hotels || [])])
      }
      setHasMore(data.hasMore || false)
    } catch (error) {
      console.error('Error fetching hotels:', error)
      // Fallback data
      const fallbackHotels = [
        {
          id: 1,
          name: 'Отель Москва',
          averageRating: 4.2,
          city: city,
          country: country,
          reservationUrl: '/reservation/1'
        },
        {
          id: 2,
          name: 'Гранд Отель Европа',
          averageRating: 4.7,
          city: city,
          country: country,
          reservationUrl: '/reservation/2'
        },
        {
          id: 3,
          name: 'Бизнес Отель Центр',
          averageRating: 3.8,
          city: city,
          country: country,
          reservationUrl: '/reservation/3'
        }
      ]
      
      if (pageNum === 1) {
        setHotels(fallbackHotels)
      } else {
        setHotels(prev => [...prev, ...fallbackHotels])
      }
      setHasMore(pageNum < 3) // Simulate 3 pages
    } finally {
      setHotelsLoading(false)
    }
  }

  const loadMoreHotels = () => {
    if (selectedCountry && selectedCity && hasMore) {
      const nextPage = page + 1
      setPage(nextPage)
      fetchHotels(selectedCountry.name, selectedCity.name, nextPage)
    }
  }

  const handleReserveHotel = async (hotelId: number) => {
    try {
      setReserving(hotelId)
      const response = await fetch(`${API_BASE}/reserve-hotel/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          ...authHeader()
        },
        body: JSON.stringify({
          hotelId: hotelId,
          country: selectedCountry?.name,
          city: selectedCity?.name
        })
      })
      
      if (!response.ok) {
        throw new Error('Failed to reserve hotel')
      }
      
      const data = await response.json()
      console.log('Hotel reserved:', data)
      
      // Find the reserved hotel to show in confirmation
      const hotel = hotels.find(h => h.id === hotelId)
      if (hotel) {
        setReservedHotel(hotel)
        setShowConfirmation(true)
      }
      
    } catch (error) {
      console.error('Error reserving hotel:', error)
      alert('Ошибка при резервировании отеля')
    } finally {
      setReserving(null)
    }
  }

  const handleGoBack = () => {
    navigate('/secret-guest')
  }

  const renderStars = (rating: number) => {
    return [...Array(5)].map((_, i) => (
      <svg
        key={i}
        className={`w-4 h-4 ${
          i < Math.floor(rating)
            ? 'text-yellow-400'
            : 'text-gray-300'
        }`}
        fill="currentColor"
        viewBox="0 0 20 20"
      >
        <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
      </svg>
    ))
  }

  return (
    <div className="app-shell bg-surface min-h-screen">
      <div className="mx-auto w-full max-w-md px-4 py-8">
        <div className="space-y-6">
          {/* Header */}
          <div className="text-center space-y-2">
            <h1 className="text-3xl font-bold text-text-primary">Выбор отеля</h1>
            <p className="text-text-secondary text-lg">Выберите отель для проверки как секретный гость</p>
          </div>

          {/* Country Selection */}
          <Card variant="elevated" className="space-y-4">
            <h2 className="text-lg font-semibold text-text-primary">Выберите страну</h2>
            <select
              className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
              value={selectedCountry?.id || ''}
              onChange={(e) => {
                const countryId = parseInt(e.target.value)
                const country = countries.find(c => c.id === countryId)
                setSelectedCountry(country || null)
              }}
              disabled={loading}
            >
              <option value="">Выберите страну...</option>
              {countries.map(country => (
                <option key={country.id} value={country.id}>
                  {country.name}
                </option>
              ))}
            </select>
          </Card>

          {/* City Selection */}
          {selectedCountry && (
            <Card variant="elevated" className="space-y-4">
              <h2 className="text-lg font-semibold text-text-primary">Выберите город</h2>
              <select
                className="w-full p-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
                value={selectedCity?.id || ''}
                onChange={(e) => {
                  const cityId = parseInt(e.target.value)
                  const city = cities.find(c => c.id === cityId)
                  setSelectedCity(city || null)
                }}
                disabled={loading}
              >
                <option value="">Выберите город...</option>
                {cities.map(city => (
                  <option key={city.id} value={city.id}>
                    {city.name}
                  </option>
                ))}
              </select>
            </Card>
          )}

          {/* Hotels List */}
          {selectedCountry && selectedCity && (
            <div className="space-y-4">
              <h2 className="text-lg font-semibold text-text-primary">
                Отели в {selectedCity.name}, {selectedCountry.name}
              </h2>
              
              {hotelsLoading && (!hotels || hotels.length === 0) ? (
                <div className="text-center py-8">
                  <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-brand mx-auto"></div>
                  <p className="mt-2 text-text-secondary">Загрузка отелей...</p>
                </div>
              ) : (hotels && hotels.length > 0) ? (
                <div className="space-y-4">
                  {hotels.map((hotel) => (
                    <Card key={hotel.id} variant="elevated" className="space-y-4">
                      <div className="flex items-start justify-between">
                        <div className="flex-1">
                          <h3 className="text-lg font-semibold text-text-primary mb-1">
                            {hotel.name}
                          </h3>
                          <p className="text-sm text-text-secondary mb-2">
                            {hotel.city}, {hotel.country}
                          </p>
                        </div>
                        <div className="flex items-center space-x-2">
                          <div className="flex items-center">
                            {renderStars(hotel.averageRating)}
                          </div>
                          <span className="text-sm font-medium text-text-primary">
                            {hotel.averageRating}
                          </span>
                        </div>
                      </div>
                      
                      <div className="flex space-x-3">
                        <Button
                          variant="outline"
                          size="sm"
                          onClick={() => window.open(hotel.hotelUrl, '_blank')}
                          className="flex-1"
                        >
                          Подробнее
                        </Button>
                        <Button
                          size="sm"
                          onClick={() => handleReserveHotel(hotel.id)}
                          disabled={reserving === hotel.id}
                          className="flex-1"
                        >
                          {reserving === hotel.id ? 'Резервируем...' : 'Выбрать'}
                        </Button>
                      </div>
                    </Card>
                  ))}
                  
                  {hasMore && (
                    <Button
                      variant="outline"
                      size="md"
                      onClick={loadMoreHotels}
                      disabled={hotelsLoading}
                      className="w-full"
                    >
                      {hotelsLoading ? 'Загрузка...' : 'Загрузить еще'}
                    </Button>
                  )}
                </div>
              ) : (
                <div className="text-center py-8">
                  <p className="text-text-secondary">Отели не найдены</p>
                </div>
              )}
            </div>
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

      {/* Confirmation Popup */}
      {showConfirmation && reservedHotel && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 max-w-md mx-4">
            <div className="text-center">
              <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
              </div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">
                Бронирование подтверждено!
              </h3>
              <p className="text-gray-600 mb-4">
                Вы успешно забронировали отель <strong>{reservedHotel.name}</strong> для проверки как секретный гость.
              </p>
              <p className="text-sm text-gray-500 mb-6">
                Детали бронирования будут отправлены вам на email.
              </p>
              <Button
                size="md"
                onClick={() => {
                  setShowConfirmation(false)
                  setReservedHotel(null)
                }}
                className="w-full"
              >
                Понятно
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
