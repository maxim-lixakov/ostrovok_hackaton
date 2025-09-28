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

interface OngoingReservation {
  id: number
  hotelName: string
  hotelLocation: string
  checkInDate: string
  checkOutDate: string
  bookingReference: string
  hotelUrl: string
  status: 'ongoing'
}

interface EstimationField {
  id: string
  name: string
  description: string
  rating: number
  comment: string
  additionalInfo: string
  hasPhoto: boolean
  hasCheckbox: boolean
  checkboxValue: boolean
}

const ESTIMATION_CRITERIA: Omit<EstimationField, 'rating' | 'comment' | 'additionalInfo' | 'hasPhoto' | 'hasCheckbox' | 'checkboxValue'>[] = [
  {
    id: 'photo_match',
    name: 'Соответствие фото и описания',
    description: 'Насколько номер/общие зоны совпадают с фото и текстом на карточке. Доказательства: фото «как есть».'
  },
  {
    id: 'room_cleanliness',
    name: 'Чистота номера при заезде',
    description: 'Пыль, пятна, постель, запахи. Фото/видео.'
  },
  {
    id: 'bathroom_cleanliness',
    name: 'Чистота санузла',
    description: 'Плесень, налёт, расходники (мыло, бумага). Фото.'
  },
  {
    id: 'technical_condition',
    name: 'Техническое состояние номера',
    description: 'Работоспособность замков, света, розеток, ТВ, кондиционера, холодильника.'
  },
  {
    id: 'noise_insulation',
    name: 'Шум и звукоизоляция',
    description: 'Уровень шума из коридора/улицы/соседей (субъективно; при возможности — дБ замер).'
  },
  {
    id: 'bed_linen',
    name: 'Кровать и постельные принадлежности',
    description: 'Матрас, подушки, бельё (чистота/качество).'
  },
  {
    id: 'temperature_ventilation',
    name: 'Температура и вентиляция',
    description: 'Настраиваемость, стабильность температуры/сквозняки/запахи.'
  },
  {
    id: 'lighting',
    name: 'Освещение',
    description: 'Достаточность/локальное освещение (рабочая зона, прикроватные), затемнение штор.'
  },
  {
    id: 'wifi',
    name: 'Интернет (Wi-Fi)',
    description: 'Скорость (замер Mbps), стабильность, качество покрытия в номере/лобби.'
  },
  {
    id: 'water_plumbing',
    name: 'Вода и сантехника',
    description: 'Давление, температура, стабильность, отсутствие протечек/запахов.'
  },
  {
    id: 'room_amenities',
    name: 'Удобства в номере',
    description: 'Чайник/кофе, сейф, утюг, фен, мини-бар, вода, халаты/тапочки.'
  },
  {
    id: 'cleaning_during_stay',
    name: 'Уборка во время проживания',
    description: 'Частота/качество/соблюдение просьб «не беспокоить».'
  },
  {
    id: 'checkin',
    name: 'Заселение (Check-in)',
    description: 'Скорость, приветливость, информирование, соблюдение запроса по типу кровати/этажу.'
  },
  {
    id: 'checkout',
    name: 'Выселение (Check-out)',
    description: 'Скорость, корректность счёта/депозита.'
  },
  {
    id: 'problem_resolution',
    name: 'Работа с запросами/проблемами',
    description: 'Реакция на жалобу/поломку: время до ответа/решения, итог.'
  },
  {
    id: 'staff_service',
    name: 'Персонал и сервис',
    description: 'Доброжелательность, компетентность, язык, проактивность.'
  },
  {
    id: 'breakfast_food',
    name: 'Завтрак/питание',
    description: 'Вкус/разнообразие/свежесть/чистота зоны питания/время работы.'
  },
  {
    id: 'common_areas',
    name: 'Общие зоны',
    description: 'Лобби, коридоры, лифты: чистота/состояние/навигация.'
  },
  {
    id: 'security',
    name: 'Безопасность',
    description: 'Освещение вокруг, камеры, работа охраны/ресепшена 24/7, пожарные выходы/планы.'
  },
  {
    id: 'accessibility',
    name: 'Доступность для маломобильных',
    description: 'Пандусы, лифты, ширина дверей, доступный номер/санузел.'
  },
  {
    id: 'location_transport',
    name: 'Локация и транспортная доступность',
    description: 'Близость к транспорту/шум магистралей/удобство подходов.'
  },
  {
    id: 'parking',
    name: 'Парковка',
    description: 'Наличие/стоимость/безопасность/доступность места.'
  },
  {
    id: 'spa_fitness',
    name: 'SPA/фитнес/бассейн',
    description: 'Наличие/состояние/чистота/работа оборудования/часы.'
  },
  {
    id: 'business_services',
    name: 'Бизнес-сервисы',
    description: 'Коворкинг/переговорки/принтеры/розетки/тихие зоны.'
  },
  {
    id: 'policies_transparency',
    name: 'Политики и прозрачность',
    description: 'Депозиты, доплаты, налоги, поздний чек-аут; соответствие обещанному.'
  },
  {
    id: 'privacy',
    name: 'Приватность',
    description: 'Шумоизоляция двери, плотность штор, отсутствие «сюрпризов».'
  },
  {
    id: 'smells',
    name: 'Запахи',
    description: 'В номере/санузле/коридорах (дым, канализация, химия).'
  },
  {
    id: 'ecology_sustainability',
    name: 'Экология/устойчивость',
    description: 'Раздельный сбор, смена полотенец по запросу, дозаторы вместо мини-бутылок.'
  },
  {
    id: 'price_quality',
    name: 'Соотношение цена/качество',
    description: 'Впечатление от набора услуг за уплаченную цену.'
  }
]

export default function OngoingReservationPage() {
  const navigate = useNavigate()
  const { id } = useParams<{ id: string }>()
  const [reservation, setReservation] = useState<OngoingReservation | null>(null)
  const [loading, setLoading] = useState(false)
  const [submitting, setSubmitting] = useState(false)
  const [estimationFields, setEstimationFields] = useState<EstimationField[]>([])
  const [finalRecommendation, setFinalRecommendation] = useState<'approved' | 'needs_improvement' | 'not_recommended'>('approved')
  const [finalComment, setFinalComment] = useState('')
  const [showSuccessPopup, setShowSuccessPopup] = useState(false)

  useEffect(() => {
    if (id) {
      fetchReservation(parseInt(id))
      initializeEstimationFields()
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
      alert('Ошибка при загрузке бронирования. Попробуйте позже.')
    } finally {
      setLoading(false)
    }
  }

  const initializeEstimationFields = () => {
    const fields = ESTIMATION_CRITERIA.map(criteria => ({
      ...criteria,
      rating: 0,
      comment: '',
      additionalInfo: '',
      hasPhoto: ['photo_match', 'room_cleanliness', 'bathroom_cleanliness', 'breakfast_food'].includes(criteria.id),
      hasCheckbox: ['room_amenities', 'accessibility', 'ecology_sustainability'].includes(criteria.id),
      checkboxValue: false
    }))
    setEstimationFields(fields)
  }

  const updateFieldRating = (fieldId: string, rating: number) => {
    setEstimationFields(prev => 
      prev.map(field => 
        field.id === fieldId ? { ...field, rating } : field
      )
    )
  }

  const updateFieldComment = (fieldId: string, comment: string) => {
    setEstimationFields(prev => 
      prev.map(field => 
        field.id === fieldId ? { ...field, comment } : field
      )
    )
  }

  const updateFieldAdditionalInfo = (fieldId: string, additionalInfo: string) => {
    setEstimationFields(prev => 
      prev.map(field => 
        field.id === fieldId ? { ...field, additionalInfo } : field
      )
    )
  }

  const updateFieldCheckbox = (fieldId: string, checkboxValue: boolean) => {
    setEstimationFields(prev => 
      prev.map(field => 
        field.id === fieldId ? { ...field, checkboxValue } : field
      )
    )
  }

  const handleSubmitEstimation = async () => {
    try {
      setSubmitting(true)
      const response = await fetch(`${API_BASE}/estimation/submit/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          ...authHeader()
        },
        body: JSON.stringify({
          reservationId: id,
          fields: estimationFields,
          finalRecommendation,
          finalComment
        })
      })
      
      if (!response.ok) {
        throw new Error('Failed to submit estimation')
      }
      
      const data = await response.json()
      console.log('Estimation submitted:', data)
      
      setShowSuccessPopup(true)
      
    } catch (error) {
      console.error('Error submitting estimation:', error)
      alert('Ошибка при отправке оценки')
    } finally {
      setSubmitting(false)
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

  const renderStars = (fieldId: string, currentRating: number) => {
    return [...Array(5)].map((_, i) => (
      <button
        key={i}
        type="button"
        className={`w-8 h-8 transition-colors duration-200 ${
          i < currentRating ? 'text-yellow-400 hover:text-yellow-500' : 'text-gray-300 hover:text-yellow-200'
        }`}
        onClick={() => updateFieldRating(fieldId, i + 1)}
        onMouseEnter={(e) => {
          // Highlight stars on hover
          const stars = e.currentTarget.parentElement?.querySelectorAll('button')
          if (stars) {
            stars.forEach((star, index) => {
              if (index <= i) {
                star.classList.add('text-yellow-400')
                star.classList.remove('text-gray-300')
              }
            })
          }
        }}
        onMouseLeave={(e) => {
          // Reset to current rating
          const stars = e.currentTarget.parentElement?.querySelectorAll('button')
          if (stars) {
            stars.forEach((star, index) => {
              if (index < currentRating) {
                star.classList.add('text-yellow-400')
                star.classList.remove('text-gray-300')
              } else {
                star.classList.add('text-gray-300')
                star.classList.remove('text-yellow-400')
              }
            })
          }
        }}
      >
        <svg className="w-full h-full" fill="currentColor" viewBox="0 0 20 20">
          <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
        </svg>
      </button>
    ))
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
            <h1 className="text-3xl font-bold text-text-primary">Оценка отеля</h1>
            <p className="text-text-secondary text-lg">Заполните форму оценки для {reservation.hotelName}</p>
          </div>

          {/* Reservation Info */}
          <Card variant="elevated" className="space-y-4">
            <div className="text-center">
              <h2 className="text-lg font-semibold text-text-primary mb-2">
                {reservation.hotelName}
              </h2>
              <p className="text-text-secondary mb-3">
                {reservation.hotelLocation}
              </p>
              <div className="flex justify-between text-sm">
                <span className="text-text-secondary">Заезд: {formatDate(reservation.checkInDate)}</span>
                <span className="text-text-secondary">Выезд: {formatDate(reservation.checkOutDate)}</span>
              </div>
            </div>
          </Card>

          {/* Estimation Form */}
          <div className="space-y-4">
            {estimationFields.map((field) => (
              <Card key={field.id} variant="elevated" className="space-y-3">
                <div>
                  <h3 className="font-semibold text-text-primary mb-1">
                    {field.name}
                  </h3>
                  <p className="text-sm text-text-secondary mb-3">
                    {field.description}
                  </p>
                </div>

                {/* Rating */}
                <div>
                  <label className="block text-sm font-medium text-text-primary mb-2">
                    Оценка (1-5): {field.rating > 0 && <span className="text-brand font-semibold">{field.rating}/5</span>}
                  </label>
                  <div className="flex space-x-1">
                    {renderStars(field.id, field.rating)}
                  </div>
                </div>

                {/* Additional Info for specific fields */}
                {field.id === 'wifi' && (
                  <div>
                    <label className="block text-sm font-medium text-text-primary mb-2">
                      Скорость интернета (Mbps):
                    </label>
                    <input
                      type="text"
                      value={field.additionalInfo}
                      onChange={(e) => updateFieldAdditionalInfo(field.id, e.target.value)}
                      placeholder="Например: 85"
                      className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
                    />
                  </div>
                )}

                {field.id === 'checkin' && (
                  <div>
                    <label className="block text-sm font-medium text-text-primary mb-2">
                      Время заселения (минуты):
                    </label>
                    <input
                      type="text"
                      value={field.additionalInfo}
                      onChange={(e) => updateFieldAdditionalInfo(field.id, e.target.value)}
                      placeholder="Например: 5"
                      className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
                    />
                  </div>
                )}

                {field.id === 'checkout' && (
                  <div>
                    <label className="block text-sm font-medium text-text-primary mb-2">
                      Время выселения (минуты):
                    </label>
                    <input
                      type="text"
                      value={field.additionalInfo}
                      onChange={(e) => updateFieldAdditionalInfo(field.id, e.target.value)}
                      placeholder="Например: 2"
                      className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
                    />
                  </div>
                )}

                {field.id === 'problem_resolution' && (
                  <div>
                    <label className="block text-sm font-medium text-text-primary mb-2">
                      Время решения проблемы:
                    </label>
                    <input
                      type="text"
                      value={field.additionalInfo}
                      onChange={(e) => updateFieldAdditionalInfo(field.id, e.target.value)}
                      placeholder="Например: 15 минут"
                      className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
                    />
                  </div>
                )}

                {/* Checkbox for amenities */}
                {field.hasCheckbox && (
                  <div className="flex items-center">
                    <input
                      type="checkbox"
                      checked={field.checkboxValue}
                      onChange={(e) => updateFieldCheckbox(field.id, e.target.checked)}
                      className="mr-2"
                    />
                    <label className="text-sm text-text-primary">
                      Все удобства в наличии
                    </label>
                  </div>
                )}

                {/* Comment */}
                <div>
                  <label className="block text-sm font-medium text-text-primary mb-2">
                    Комментарий:
                  </label>
                  <textarea
                    value={field.comment}
                    onChange={(e) => updateFieldComment(field.id, e.target.value)}
                    placeholder="Опишите ваши наблюдения..."
                    rows={3}
                    className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
                  />
                </div>

                {/* Photo upload for specific fields */}
                {field.hasPhoto && (
                  <div>
                    <label className="block text-sm font-medium text-text-primary mb-2">
                      Фото:
                    </label>
                    <input
                      type="file"
                      accept="image/*"
                      className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
                    />
                  </div>
                )}
              </Card>
            ))}
          </div>

          {/* Final Recommendation */}
          <Card variant="elevated" className="space-y-4">
            <h3 className="text-lg font-semibold text-text-primary">Итоговая рекомендация</h3>
            
            <div>
              <label className="block text-sm font-medium text-text-primary mb-2">
                Рекомендация: (Текущий выбор: {finalRecommendation})
              </label>
              <div className="space-y-2">
                <label className="flex items-center cursor-pointer">
                  <input
                    type="radio"
                    name="recommendation"
                    value="approved"
                    checked={finalRecommendation === 'approved'}
                    onChange={(e) => {
                      console.log('Radio button changed to:', e.target.value)
                      setFinalRecommendation(e.target.value as 'approved' | 'needs_improvement' | 'not_recommended')
                    }}
                    className="mr-3 w-4 h-4 text-brand focus:ring-brand cursor-pointer"
                  />
                  <span className="text-sm text-text-primary">Рекомендую</span>
                </label>
                <label className="flex items-center cursor-pointer">
                  <input
                    type="radio"
                    name="recommendation"
                    value="needs_improvement"
                    checked={finalRecommendation === 'needs_improvement'}
                    onChange={(e) => {
                      console.log('Radio button changed to:', e.target.value)
                      setFinalRecommendation(e.target.value as 'approved' | 'needs_improvement' | 'not_recommended')
                    }}
                    className="mr-3 w-4 h-4 text-brand focus:ring-brand cursor-pointer"
                  />
                  <span className="text-sm text-text-primary">Нужны улучшения</span>
                </label>
                <label className="flex items-center cursor-pointer">
                  <input
                    type="radio"
                    name="recommendation"
                    value="not_recommended"
                    checked={finalRecommendation === 'not_recommended'}
                    onChange={(e) => {
                      console.log('Radio button changed to:', e.target.value)
                      setFinalRecommendation(e.target.value as 'approved' | 'needs_improvement' | 'not_recommended')
                    }}
                    className="mr-3 w-4 h-4 text-brand focus:ring-brand cursor-pointer"
                  />
                  <span className="text-sm text-text-primary">Не рекомендую</span>
                </label>
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium text-text-primary mb-2">
                Итоговый комментарий:
              </label>
              <textarea
                value={finalComment}
                onChange={(e) => setFinalComment(e.target.value)}
                placeholder="Краткий комментарий к вашей рекомендации..."
                rows={3}
                className="w-full p-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-brand focus:border-brand"
              />
            </div>
          </Card>

          {/* Submit Button */}
          <Button
            size="lg"
            onClick={handleSubmitEstimation}
            disabled={submitting}
            className="w-full"
          >
            {submitting ? 'Отправляю...' : 'Отправить оценку'}
          </Button>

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

      {/* Success Popup */}
      {showSuccessPopup && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 max-w-md mx-4">
            <div className="text-center">
              <div className="w-16 h-16 bg-green-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <svg className="w-8 h-8 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                </svg>
              </div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">
                Оценка отправлена!
              </h3>
              <p className="text-gray-600 mb-4">
                Ваша оценка отеля успешно сохранена. Спасибо за участие в программе &quot;Секретный гость&quot;!
              </p>
              <p className="text-green-600 font-medium mb-4">
                🎉 Промокод доступен в профиле за заполнение формы!
              </p>
              <Button
                size="md"
                onClick={() => {
                  setShowSuccessPopup(false)
                  navigate('/secret-guest')
                }}
                className="w-full"
              >
                Вернуться в главное меню
              </Button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
