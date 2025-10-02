# Секретный гость (Secret Guest) - Ostrovok Hackathon

Прототип функционала "Секретного гостя" для Островка, позволяющий пользователям участвовать в программе контроля качества отелей.

- [Демо-видео](https://drive.google.com/file/d/1yJp4-rJleG6Vv30E_1gkxWPJyO7DKm7W/view?usp=sharing)
- [Развернутый сервис](https://mtsetl.ru/)
- [Telegram App](https://t.me/ostrovok_secret_guest_bot)

<table>
  <tr>
    <td><img src="https://drive.google.com/uc?export=view&id=1lXbRDUYrha2EhF1LVX1b_u5hgBTkUopi" height="400"></td>
    <td><img src="https://drive.google.com/uc?export=view&id=1hOgfxhrRbWhLDl0u2UyrHZcku49_oyCX" height="400"></td>
    <td><img src="https://drive.google.com/uc?export=view&id=18DiFehzQ89OakayNb1VpPAWz-jWSMKkG" height="400"></td>
  </tr>
</table>


## Быстрый старт

### Локальная разработка (без Telegram бота)

```bash
git clone git@github.com:ostrovok-hackathon-2025/dorm-gophers.git
# либо git clone https://github.com/ostrovok-hackathon-2025/dorm-gophers.git
cd dorm-gophers
cp .env.example .env
docker compose up --build
# открыть http://localhost:8080 (frontend)
# открыть http://localhost:8001/admin (admin panel)
# либо открыть http://localhost (frontend) и http://localhost/admin (admin panel),
# так как в проекте настроен nginx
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
- PostgreSQL 16

Настройка UI:
- `VITE_API_BASE_URL` (по умолчанию `http://localhost:8000/api/v1`) - Базовый URL-адрес серверного API
- `VITE_APP_BASE` (по умолчанию `/`) - Необязательно: если вы размещаете сервер по другому пути, установите базовый для маршрутизатора, например, /app
- `VITE_AUTH_DISABLED` (по умолчанию `true`, для разработки используйте `false`) - Переключатель: отключите проверку авторизации и разрешите любому пользователю авторизоваться в UI
true  -> фронт НЕ вызывает /auth/login, пускает всех, false -> нормальная авторизация

Настройка Telegram-бота:
- `TELEGRAM_BOT_TOKEN` (ваш токен телеграм бота, для локального запуска надо создать нового бота в телеграмме и положить сюда токен, иначе локально не заработает)
- `WEB_APP_URL` (ссылка на развернутый сервис, по умолчанию `http://localhost:8080`)

Конфигурация базы данных:
- `POSTGRES_DB` (по умолчанию `secret_guest`)
- `POSTGRES_USER` (по умолчанию `secret_guest`)
- `POSTGRES_PASSWORD` (по умолчанию `your_secure_password_here`)
- `SECRET_GUEST__DATABASE__URL` (по умолчанию `postgresql+asyncpg://secret_guest:your_secure_password_here@db:5432/secret_guest`)

Конфигурация Django Admin Panel:
- `TZ` (таймзона, по умолчанию `Europe/Moscow`)
- `SECRET_KEY` (секретный ключ Django, по умолчанию `your_django_secret_key_here_change_this_in_production`)
- `DEBUG` (дебаг режим для разработки, по умолчанию `False`)
- `ALLOWED_HOSTS` (разрешенный хосты для работы CORS, по умолчанию `localhost,127.0.0.1,example.com,www.example.com,your_server_ip`)

Конфигурация FastAPI Backend:
- `TZ` (таймзона, по умолчанию `Europe/Moscow`)
- `SECRET_GUEST__DATABASE__URL` (ссылка для подключения к PostgreSQL)
- `SECRET_GUEST__SERVER__DEBUG` (дебаг режим для разработки, по умолчанию `False`)
- `SECRET_GUEST__AUTH__AUTHJWT_SECRET_KEY` (секрет для JWT токенов, по умолчанию `generate_another_random_string`)


## Сидирование

Тестовые данные находятся внутри проекта `secret_guest/secret_guest/db/seeds` и заполнение базы данными происходит
при старте контейнера с бэкендом - `secret_guest/secret_guest/db/scripts`.

```bash
# если сервис был запущен до этого
docker compose down -v
# стартанет контейнер и запустить процесс по заполнению тестовых данных
docker compose up -d --build
```

## Маршруты

- / — UI (React frontend) - http://localhost:8080
- /admin — Админ панель с аналитикой - http://localhost:8001/admin
- /api/ — FastAPI endpoints - http://localhost:8000/api/v1
- /health — endpoint для проверки "здоровья" сервиса - (http://localhost:8080/health, http://localhost:8001/health/)

## Доступные аккаунты

### Обычный пользователь
- **Email:** ivanovdm@ostrovok.ru
- **Пароль:** user123

### Секретный гость
- **Email:** alex.petrov@ostrovok.ru
- **Пароль:** guest123

## Важные замечания

### Структура проекта

- `frontend/` - React приложение с Telegram WebApp поддержкой
- `secret_guest/` - FastAPI сервер (основной backend)
- `admin-panel/` - Django Админ панель с аналитикой и дашбордами для менеджеров Островка
- `telegram-bot/` - Telegram бот (не работает локально без токена)

### Telegram Bot
Telegram бот не будет работать при локальном развертывании, так как отсутствует токен бота в переменных окружения

### Порты сервисов:
- **Frontend**: 8080 (React приложение)
- **FastAPI Backend**: 8000 (основной API)
- **Django Admin**: 8001 (админ панель с аналитикой)
- **PostgreSQL**: 5432 (база данных)
- **Nginx**: 80/443 (прокси и SSL)
