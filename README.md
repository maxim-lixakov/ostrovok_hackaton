# Секретный гость (Secret Guest) - Ostrovok Hackathon

Прототип функционала "Секретного гостя" для Островка, позволяющий пользователям участвовать в программе контроля качества отелей.

- [Демо-видео](#) (будет добавлено)
- [Развернутый сервис](#) (опционально)

## Быстрый старт

### Локальная разработка (без Telegram бота)

```bash
git clone <URL репозитория>
cd dorm-gophers
cp .env.example .env
docker compose up --build
# открыть http://localhost:8080 (frontend)
# открыть http://localhost:8001/admin (admin panel)
```

### Production (с Telegram ботом)

```bash
# Запуск всех сервисов включая Telegram бота
docker compose --profile production up --build

# Или запуск только Telegram бота
docker compose up -d telegram-bot
```

### Команды для управления Telegram ботом

```bash
# Запуск только Telegram бота (для production)
docker compose up -d telegram-bot

# Остановка Telegram бота
docker compose stop telegram-bot

# Просмотр логов Telegram бота
docker compose logs telegram-bot
```

## Зависимости и переменные окружения

Рекомендованные ресурсы:
- 2 CPU cores
- 4GB RAM
- PostgreSQL 16 (в docker-compose.yml как db)
- Redis (опционально)

Переменные окружения:
- APP_PORT (по умолчанию 8080)
- DB_URL (пример: postgres://secret_guest:your_secure_password_here@db:5432/secret_guest)
- SECRET_KEY (Django secret key)
- DEBUG (по умолчанию True)

## Сидирование

```bash
# создаем таблицы/данные
docker compose exec secret-guest python -m secret_guest.db.migrations
docker compose exec admin-panel python manage.py migrate
```

## Маршруты/доступ

- / — UI (React frontend) - http://localhost:8080
- /admin — Django Admin Panel с аналитикой - http://localhost:8001/admin
- /health — 200 OK, JSON { "status": "ok" }
- /api/ — FastAPI endpoints - http://localhost:8000/api/v1
- **Admin Panel Credentials:**
  - Email: `guest@example.com` / Password: `guest123`
  - Email: `manager@example.com` / Password: `manager123`
  - Email: `user@example.com` / Password: `user123`
- **Database:** PostgreSQL with existing data from FastAPI backend

## Структура проекта

- `frontend/` - React приложение с Telegram WebApp поддержкой
- `secret_guest/` - FastAPI сервер (основной backend)
- `admin-panel/` - Django Admin Panel с аналитикой и дашбордами
- `telegram-bot/` - Telegram бот (не работает локально без токена)
- `docker-compose.yml` - Production конфигурация

## Админ панель

Django Admin Panel включает:
- Управление пользователями, отелями, бронированиями
- Аналитические дашборды с графиками
- Фильтры и поиск по всем моделям
- Экспорт данных в различных форматах
- Статистика по критериям оценки и рейтингам

### Особенности админ панели:
- **Аналитика**: Дашборды с графиками по статусам бронирований и визитов
- **Фильтрация**: Расширенные фильтры для всех моделей
- **Экспорт**: Возможность экспорта данных в CSV/Excel
- **Поиск**: Полнотекстовый поиск по всем полям
- **Статистика**: Средние рейтинги, топ отели, активность пользователей

## Важные замечания

### Telegram Bot
Telegram бот не будет работать при локальном развертывании, так как отсутствует токен бота в переменных окружения

### Порты сервисов:
- **Frontend**: 8080 (React приложение)
- **FastAPI Backend**: 8000 (основной API)
- **Django Admin**: 8001 (админ панель с аналитикой)
- **PostgreSQL**: 5432 (база данных)
- **Nginx**: 80/443 (прокси и SSL)