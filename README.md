# Secret Guest — Frontend (Трек «Секретный гость»)

React + Vite + TS + Tailwind. Sign In и Главная. /health через nginx.

## Start

```bash
cp .env.example .env
docker compose up --build
```

## Dev
```bash
cp .env.example .env
docker compose -f docker-compose.dev.yml up --build
```

## Backend API
- POST /api/auth/login -> { token }
- GET /api/auth/me -> { id, email, name }

## Admin hardcode
admin@ostrovok.ru / admin -> token admin-dev-token
