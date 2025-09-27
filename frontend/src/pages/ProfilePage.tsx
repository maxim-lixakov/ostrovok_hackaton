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

interface UserProfile {
  id: number
  firstName: string
  lastName: string
  middleName?: string
  email: string
  phone: string
  dateOfBirth?: string
  registrationDate: string
  secretGuestStatus: string
}

interface PromoCode {
  id: number
  code: string
  description: string
  discount: number
  validUntil: string
  isUsed: boolean
}

export default function ProfilePage() {
  const navigate = useNavigate()
  const [profile, setProfile] = useState<UserProfile | null>(null)
  const [promoCodes, setPromoCodes] = useState<PromoCode[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchProfileData()
  }, [])

  const fetchProfileData = async () => {
    try {
      setLoading(true)
      
      // Fetch user profile
      const profileResponse = await fetch(`${API_BASE}/profile/`, {
        headers: { ...authHeader() }
      })
      
      if (!profileResponse.ok) {
        throw new Error('Failed to fetch profile')
      }
      const profileData = await profileResponse.json()
      console.log('Profile data:', profileData)
      setProfile(profileData)
      
      // Fetch promocodes
      const promoCodesResponse = await fetch(`${API_BASE}/profile/promocodes/`, {
        headers: { ...authHeader() }
      })
      
      if (!promoCodesResponse.ok) {
        throw new Error('Failed to fetch promocodes')
      }
      const promoCodesData = await promoCodesResponse.json()
      console.log('Promocodes data:', promoCodesData)
      setPromoCodes(promoCodesData)
      
    } catch (error) {
      console.error('Error fetching profile data:', error)
      // Fallback data for development/testing
      setProfile({
        id: 1,
        firstName: "Анна",
        lastName: "Смирнова",
        middleName: "Владимировна",
        email: "anna.smirnova@example.com",
        phone: "+7 (999) 123-45-67",
        dateOfBirth: "15.08.1990",
        registrationDate: "15.03.2024",
        secretGuestStatus: "Активный секретный гость"
      })
      setPromoCodes([])
    } finally {
      setLoading(false)
    }
  }

  const handleGoBack = () => {
    navigate('/secret-guest')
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
            <h1 className="text-3xl font-bold text-text-primary">Профиль</h1>
            <p className="text-text-secondary text-lg">Личные данные и промокоды</p>
          </div>

          {/* Personal Information */}
          <Card variant="elevated" className="space-y-6">
            <div className="flex items-center space-x-3">
              <div className="w-12 h-12 bg-brand/10 rounded-xl flex items-center justify-center">
                <svg className="w-6 h-6 text-brand" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z" />
                </svg>
              </div>
              <h2 className="text-xl font-semibold text-text-primary">Личные данные</h2>
            </div>

            {profile && (
              <div className="space-y-4">
                <div className="grid grid-cols-1 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-text-secondary mb-1">ФИО</label>
                    <p className="text-text-primary">
                      {profile.lastName} {profile.firstName} {profile.middleName || ''}
                    </p>
                  </div>
                  
                  <div>
                    <label className="block text-sm font-medium text-text-secondary mb-1">Email</label>
                    <p className="text-text-primary">{profile.email}</p>
                  </div>
                  
                  <div>
                    <label className="block text-sm font-medium text-text-secondary mb-1">Телефон</label>
                    <p className="text-text-primary">{profile.phone}</p>
                  </div>
                  
                  {profile.dateOfBirth && (
                    <div>
                      <label className="block text-sm font-medium text-text-secondary mb-1">Дата рождения</label>
                      <p className="text-text-primary">{profile.dateOfBirth}</p>
                    </div>
                  )}
                  
                  <div>
                    <label className="block text-sm font-medium text-text-secondary mb-1">Дата регистрации</label>
                    <p className="text-text-primary">{profile.registrationDate}</p>
                  </div>
                  
                  <div>
                    <label className="block text-sm font-medium text-text-secondary mb-1">Статус</label>
                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-brand/10 text-brand">
                      {profile.secretGuestStatus}
                    </span>
                  </div>
                </div>
              </div>
            )}
          </Card>

          {/* Promocodes and Discounts */}
          <Card variant="elevated" className="space-y-6">
            <div className="flex items-center space-x-3">
              <div className="w-12 h-12 bg-brand/10 rounded-xl flex items-center justify-center">
                <svg className="w-6 h-6 text-brand" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z" />
                </svg>
              </div>
              <h2 className="text-xl font-semibold text-text-primary">Промокоды и скидки</h2>
            </div>

            {promoCodes.length > 0 ? (
              <div className="space-y-4">
                {promoCodes.map((promo) => (
                  <div 
                    key={promo.id} 
                    className={`p-4 rounded-xl border-2 ${
                      promo.isUsed 
                        ? 'bg-gray-50 border-gray-200' 
                        : 'bg-brand/5 border-brand/20'
                    }`}
                  >
                    <div className="flex items-center justify-between mb-2">
                      <span className="font-mono text-lg font-bold text-text-primary">
                        {promo.code}
                      </span>
                      <span className={`px-2 py-1 rounded-full text-xs font-medium ${
                        promo.isUsed 
                          ? 'bg-gray-200 text-gray-600' 
                          : 'bg-brand/10 text-brand'
                      }`}>
                        {promo.isUsed ? 'Использован' : 'Активен'}
                      </span>
                    </div>
                    
                    <p className="text-text-secondary text-sm mb-2">
                      {promo.description}
                    </p>
                    
                    <div className="flex items-center justify-between">
                      <span className="text-lg font-semibold text-brand">
                        Скидка {promo.discount}%
                      </span>
                      <span className="text-sm text-text-secondary">
                        Действует до {promo.validUntil}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="text-center py-8">
                <div className="w-16 h-16 bg-gray-100 rounded-full flex items-center justify-center mx-auto mb-4">
                  <svg className="w-8 h-8 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M7 7h.01M7 3h5c.512 0 1.024.195 1.414.586l7 7a2 2 0 010 2.828l-7 7a2 2 0 01-2.828 0l-7-7A1.994 1.994 0 013 12V7a4 4 0 014-4z" />
                  </svg>
                </div>
                <p className="text-text-secondary">У вас пока нет активных промокодов</p>
              </div>
            )}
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
