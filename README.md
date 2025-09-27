# Секретный гость (Secret Guest) - Ostrovok Hackathon

Прототип функционала "Секретного гостя" для Островка, позволяющий пользователям участвовать в программе контроля качества отелей.

- [Демо-видео](#) (будет добавлено)
- [Развернутый сервис](#) (опционально)

## Быстрый старт

```bash
git clone <URL репозитория>
cd dorm-gophers
cp .env.example .env
docker compose up --build
# открыть http://localhost:8080
```

## Зависимости и переменные окружения

Рекомендованные ресурсы:
- 2 CPU cores
- 4GB RAM
- PostgreSQL 16 (в docker-compose.yml как db)
- Redis (опционально)

Переменные окружения:
- APP_PORT (по умолчанию 8080)
- DB_URL (пример: postgres://app:app@db:5432/app)
- SECRET_KEY (Django secret key)
- DEBUG (по умолчанию True)

## Сидирование

```bash
# создаем таблицы/данные
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py loaddata fixtures/initial_data.json
```

## Маршруты/доступ

- / — UI (React frontend)
- /health — 200 OK, JSON { "status": "ok" }
- /api/ — Django API endpoints
- Тестовый пользователь: admin@ostrovok.ru / admin123

## Структура проекта

- `frontend/` - React приложение с Telegram WebApp поддержкой
- `backend/` - Django API сервер
- `docker-compose.yml` - Production конфигурация
- `docker-compose.dev.yml` - Development конфигурация