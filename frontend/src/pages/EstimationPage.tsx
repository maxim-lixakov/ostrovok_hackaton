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

interface EstimationField {
  id: string
  name: string
  rating: number
  comment?: string
  additionalInfo?: string
}

interface EstimationData {
  id: number
  hotelName: string
  hotelLocation: string
  visitDate: string
  visitPeriod: string
  averageRating: number
  fields: EstimationField[]
  finalComment: string
  recommendation: 'approved' | 'needs_improvement' | 'not_recommended'
}

export default function EstimationPage() {
  const navigate = useNavigate()
  const { id } = useParams<{ id: string }>()
  const [estimation, setEstimation] = useState<EstimationData | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (id) {
      fetchEstimation(parseInt(id))
    }
  }, [id])

  const fetchEstimation = async (estimationId: number) => {
    try {
      setLoading(true)
      
      const response = await fetch(`${API_BASE}/estimation/${estimationId}/`, {
        headers: { ...authHeader() }
      })
      
      if (!response.ok) {
        throw new Error('Failed to fetch estimation')
      }
      const data = await response.json()
      console.log('Estimation data:', data)
      setEstimation(data)
      
    } catch (error) {
      console.error('Error fetching estimation:', error)
      // Fallback data for development/testing
      setEstimation({
        id: estimationId,
        hotelName: "Отель Москва",
        hotelLocation: "Москва, Россия",
        visitDate: "15.09.2024",
        visitPeriod: "15-17 сентября 2024",
        averageRating: 4.2,
        fields: [
          {
            id: "photo_match",
            name: "Соответствие фото и описания",
            rating: 4,
            comment: "Номер полностью соответствует фотографиям на сайте. Все зоны выглядят как на карточке.",
            additionalInfo: "Фото приложены"
          },
          {
            id: "room_cleanliness",
            name: "Чистота номера при заезде",
            rating: 5,
            comment: "Номер идеально чистый, постель свежая, никаких запахов.",
            additionalInfo: "Фото/видео приложены"
          },
          {
            id: "bathroom_cleanliness",
            name: "Чистота санузла",
            rating: 4,
            comment: "Санузел чистый, все расходники в наличии.",
            additionalInfo: "Фото приложены"
          },
          {
            id: "technical_condition",
            name: "Техническое состояние номера",
            rating: 3,
            comment: "Все работает, но кондиционер шумит.",
            additionalInfo: "Неисправности: шумный кондиционер"
          },
          {
            id: "noise_insulation",
            name: "Шум и звукоизоляция",
            rating: 4,
            comment: "Хорошая звукоизоляция, шума с улицы не слышно.",
            additionalInfo: "Уровень шума: 35 дБ"
          },
          {
            id: "bed_linen",
            name: "Кровать и постельные принадлежности",
            rating: 5,
            comment: "Отличный матрас, качественное белье, подушки удобные.",
            additionalInfo: "Качество: премиум"
          },
          {
            id: "temperature_ventilation",
            name: "Температура и вентиляция",
            rating: 4,
            comment: "Температура регулируется хорошо, сквозняков нет.",
            additionalInfo: "Настройка: автоматическая"
          },
          {
            id: "lighting",
            name: "Освещение",
            rating: 4,
            comment: "Достаточное освещение, есть прикроватные лампы.",
            additionalInfo: "Тип: LED"
          },
          {
            id: "wifi",
            name: "Интернет (Wi-Fi)",
            rating: 5,
            comment: "Быстрый и стабильный интернет.",
            additionalInfo: "Скорость: 85 Mbps"
          },
          {
            id: "water_plumbing",
            name: "Вода и сантехника",
            rating: 4,
            comment: "Хорошее давление, стабильная температура.",
            additionalInfo: "Давление: нормальное"
          },
          {
            id: "room_amenities",
            name: "Удобства в номере",
            rating: 4,
            comment: "Все необходимое есть: чайник, сейф, фен, мини-бар.",
            additionalInfo: "Наличие: полный набор"
          },
          {
            id: "cleaning_during_stay",
            name: "Уборка во время проживания",
            rating: 5,
            comment: "Ежедневная качественная уборка, соблюдение просьб.",
            additionalInfo: "Частота: ежедневно"
          },
          {
            id: "checkin",
            name: "Заселение (Check-in)",
            rating: 4,
            comment: "Быстрое заселение, приветливый персонал.",
            additionalInfo: "Время: 5 минут"
          },
          {
            id: "checkout",
            name: "Выселение (Check-out)",
            rating: 5,
            comment: "Мгновенное выселение, счет корректный.",
            additionalInfo: "Время: 2 минуты"
          },
          {
            id: "problem_resolution",
            name: "Работа с запросами/проблемами",
            rating: 4,
            comment: "Быстро реагируют на запросы, решают проблемы.",
            additionalInfo: "Время ответа: 15 минут"
          },
          {
            id: "staff_service",
            name: "Персонал и сервис",
            rating: 5,
            comment: "Очень дружелюбный и компетентный персонал.",
            additionalInfo: "Языки: русский, английский"
          },
          {
            id: "breakfast_food",
            name: "Завтрак/питание",
            rating: 4,
            comment: "Вкусный завтрак, хороший выбор блюд.",
            additionalInfo: "Фото линии приложены"
          },
          {
            id: "common_areas",
            name: "Общие зоны",
            rating: 4,
            comment: "Чистые лобби и коридоры, хорошая навигация.",
            additionalInfo: "Состояние: отличное"
          },
          {
            id: "security",
            name: "Безопасность",
            rating: 5,
            comment: "Хорошее освещение, работают камеры, охрана 24/7.",
            additionalInfo: "Охрана: круглосуточно"
          },
          {
            id: "accessibility",
            name: "Доступность для маломобильных",
            rating: 3,
            comment: "Есть пандусы, но лифт узковат.",
            additionalInfo: "Пандусы: есть, лифт: ограничен"
          },
          {
            id: "location_transport",
            name: "Локация и транспортная доступность",
            rating: 5,
            comment: "Отличное расположение, близко к метро.",
            additionalInfo: "До метро: 3 минуты"
          },
          {
            id: "parking",
            name: "Парковка",
            rating: 4,
            comment: "Есть парковка, безопасная, но платная.",
            additionalInfo: "Стоимость: 500 руб/день"
          },
          {
            id: "spa_fitness",
            name: "SPA/фитнес/бассейн",
            rating: 4,
            comment: "Хороший фитнес-зал, бассейн чистый.",
            additionalInfo: "Часы работы: 6:00-23:00"
          },
          {
            id: "business_services",
            name: "Бизнес-сервисы",
            rating: 3,
            comment: "Есть коворкинг, но мало розеток.",
            additionalInfo: "Коворкинг: есть, розетки: мало"
          },
          {
            id: "policies_transparency",
            name: "Политики и прозрачность",
            rating: 4,
            comment: "Все прозрачно, никаких скрытых платежей.",
            additionalInfo: "Депозит: 2000 руб"
          },
          {
            id: "privacy",
            name: "Приватность",
            rating: 5,
            comment: "Отличная звукоизоляция, плотные шторы.",
            additionalInfo: "Шумоизоляция: отличная"
          },
          {
            id: "smells",
            name: "Запахи",
            rating: 4,
            comment: "Никаких неприятных запахов.",
            additionalInfo: "Запахи: отсутствуют"
          },
          {
            id: "ecology_sustainability",
            name: "Экология/устойчивость",
            rating: 3,
            comment: "Есть раздельный сбор, но мини-бутылки в номере.",
            additionalInfo: "Раздельный сбор: есть"
          },
          {
            id: "price_quality",
            name: "Соотношение цена/качество",
            rating: 4,
            comment: "Хорошее соотношение за такую цену.",
            additionalInfo: "Цена: 8000 руб/ночь"
          }
        ],
        finalComment: "В целом отель хороший, но есть несколько моментов для улучшения. Персонал отличный, номера чистые, но техническое состояние можно улучшить. Рекомендую для деловых поездок.",
        recommendation: 'approved'
      })
    } finally {
      setLoading(false)
    }
  }

  const handleGoBack = () => {
    navigate('/secret-guest')
  }

  const getRecommendationText = (recommendation: string) => {
    switch (recommendation) {
      case 'approved':
        return 'Рекомендуется'
      case 'needs_improvement':
        return 'Требуются улучшения'
      case 'not_recommended':
        return 'Не рекомендуется'
      default:
        return 'Неизвестно'
    }
  }

  const getRecommendationColor = (recommendation: string) => {
    switch (recommendation) {
      case 'approved':
        return 'bg-green-100 text-green-800'
      case 'needs_improvement':
        return 'bg-yellow-100 text-yellow-800'
      case 'not_recommended':
        return 'bg-red-100 text-red-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  const renderStars = (rating: number) => {
    return [...Array(5)].map((_, i) => (
      <svg
        key={i}
        className={`w-4 h-4 ${
          i < rating ? 'text-yellow-400' : 'text-gray-300'
        }`}
        fill="currentColor"
        viewBox="0 0 20 20"
      >
        <path d="M9.049 2.927c.3-.921 1.603-.921 1.902 0l1.07 3.292a1 1 0 00.95.69h3.462c.969 0 1.371 1.24.588 1.81l-2.8 2.034a1 1 0 00-.364 1.118l1.07 3.292c.3.921-.755 1.688-1.54 1.118l-2.8-2.034a1 1 0 00-1.175 0l-2.8 2.034c-.784.57-1.838-.197-1.539-1.118l1.07-3.292a1 1 0 00-.364-1.118L2.98 8.72c-.783-.57-.38-1.81.588-1.81h3.461a1 1 0 00.951-.69l1.07-3.292z" />
      </svg>
    ))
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

  if (!estimation) {
    return (
      <div className="app-shell bg-surface min-h-screen">
        <div className="mx-auto w-full max-w-md px-4 py-8">
          <div className="text-center">
            <p className="text-text-secondary">Оценка не найдена</p>
            <Button onClick={handleGoBack} className="mt-4">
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
            <p className="text-text-secondary text-lg">Детальная оценка как секретный гость</p>
          </div>

          {/* Hotel Info */}
          <Card variant="elevated" className="space-y-4">
            <div className="text-center space-y-2">
              <h2 className="text-xl font-semibold text-text-primary">
                {estimation.hotelName}
              </h2>
              <p className="text-text-secondary">{estimation.hotelLocation}</p>
              <div className="flex items-center justify-center space-x-2">
                <div className="flex items-center">
                  {renderStars(Math.floor(estimation.averageRating))}
                </div>
                <span className="text-lg font-medium text-text-primary">
                  {estimation.averageRating}
                </span>
              </div>
              <div className="text-sm text-text-secondary">
                <p>Период: {estimation.visitPeriod}</p>
                <p>Дата: {estimation.visitDate}</p>
              </div>
            </div>
          </Card>

          {/* Estimation Fields */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold text-text-primary">Детальная оценка</h3>
            {estimation.fields.map((field) => (
              <Card key={field.id} variant="elevated" className="space-y-3">
                <div className="flex items-center justify-between">
                  <h4 className="font-medium text-text-primary">{field.name}</h4>
                  <div className="flex items-center space-x-2">
                    <div className="flex items-center">
                      {renderStars(field.rating)}
                    </div>
                    <span className="text-sm font-medium text-text-primary">
                      {field.rating}/5
                    </span>
                  </div>
                </div>
                
                {field.comment && (
                  <p className="text-sm text-text-secondary">{field.comment}</p>
                )}
                
                {field.additionalInfo && (
                  <div className="text-xs text-text-secondary bg-gray-50 p-2 rounded">
                    <strong>Дополнительно:</strong> {field.additionalInfo}
                  </div>
                )}
              </Card>
            ))}
          </div>

          {/* Final Comment */}
          <Card variant="elevated" className="space-y-3">
            <h3 className="font-semibold text-text-primary">Итоговый комментарий</h3>
            <p className="text-text-secondary">{estimation.finalComment}</p>
            <div className="flex items-center justify-between">
              <span className="text-sm text-text-secondary">Рекомендация:</span>
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${getRecommendationColor(estimation.recommendation)}`}>
                {getRecommendationText(estimation.recommendation)}
              </span>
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
