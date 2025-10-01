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
# либо открыть http://localhost (frontend) и http://localhost/admin (admin panel), так как в проекте настроен nginx
```

### Production (с Telegram ботом)

```bash
# Запуск всех сервисов включая Telegram бота
docker compose --profile production up --build
```

## Зависимости и переменные окружения

Рекомендованные ресурсы:
- 2 CPU cores
- 4GB RAM
- PostgreSQL 16 (в docker-compose.yml как db)

## Маршруты/доступ

- / — UI (React frontend) - http://localhost:8080
- /admin — Админ панель с аналитикой - http://localhost:8001/admin
- /api/ — FastAPI endpoints - http://localhost:8000/api/v1
- /health — endpoint для проверки "здоровья" сервиса
- **Database:** PostgreSQL with existing data from FastAPI backend

## Структура проекта

- `frontend/` - React приложение с Telegram WebApp поддержкой
- `secret_guest/` - FastAPI сервер (основной backend)
- `admin-panel/` - Django Админ панель с аналитикой и дашбордами для менеджеров Островка
- `telegram-bot/` - Telegram бот (не работает локально без токена)


## Важные замечания

### Telegram Bot
Telegram бот не будет работать при локальном развертывании, так как отсутствует токен бота в переменных окружения

### Порты сервисов:
- **Frontend**: 8080 (React приложение)
- **FastAPI Backend**: 8000 (основной API)
- **Django Admin**: 8001 (админ панель с аналитикой)
- **PostgreSQL**: 5432 (база данных)
- **Nginx**: 80/443 (прокси и SSL)