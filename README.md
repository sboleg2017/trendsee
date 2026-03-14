# Trendsee — Сервис ленты публикаций

Fullstack-приложение: **FastAPI** (backend) + **Vue.js 3** (frontend).  
Лента публикаций с JWT-авторизацией, кэшированием в Redis и вёрсткой по макету Figma.

---

## Быстрый старт

```bash
git clone <repo-url>
cd trendsee
docker-compose up --build
```

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **Swagger UI:** http://localhost:8000/docs

> Всё поднимается одной командой. Docker сам создаёт БД, таблицы и запускает все сервисы.

---

## Структура проекта

```
trendsee/
├── docker-compose.yml           # 4 сервиса: web, frontend, db, redis
├── Dockerfile                   # Python 3.12
├── requirements.txt             # FastAPI, asyncpg, redis, pyjwt
├── .env                         # Переменные окружения
│
├── app/                         # ══ BACKEND (FastAPI) ══
│   ├── main.py                  # Точка входа, lifespan, CORS, роутеры
│   ├── api/                     # Эндпоинты
│   │   ├── users.py             # CRUD пользователей + JWT
│   │   └── publications.py      # CRUD публикаций + пагинация
│   ├── core/                    # Конфигурация и DI
│   │   ├── config.py            # Pydantic Settings (.env)
│   │   ├── dependencies.py      # DI: DB pool, Redis client
│   │   ├── service_dependencies.py  # DI: UserService, PublicationService
│   │   └── security.py          # JWT: создание, проверка, get_current_user
│   ├── db/                      # Подключения к базам
│   │   ├── postgres.py          # Async asyncpg pool (с retry)
│   │   ├── redis.py             # Async redis.asyncio client
│   │   └── init_db.py           # Автосоздание таблиц при старте
│   ├── schemas/                 # Pydantic-схемы валидации
│   │   ├── user.py
│   │   └── publication.py
│   └── services/                # Бизнес-логика
│       ├── user_service.py      # CRUD пользователей (asyncpg)
│       └── publication_service.py  # CRUD + кэш Redis 10 мин + sleep(2)
│
└── frontend/                    # ══ FRONTEND (Vue.js 3) ══
    ├── Dockerfile               # Node 20
    ├── package.json             # Vue 3, Vue Router, Axios
    ├── vite.config.js           # Proxy /api → backend
    ├── index.html
    └── src/
        ├── main.js              # Точка входа
        ├── App.vue              # Layout: сайдбар + контент
        ├── api/
        │   └── index.js         # Axios + JWT auto-inject
        ├── composables/
        │   └── useInfiniteScroll.js  # Infinite scroll (500px)
        ├── components/
        │   ├── AppSidebar.vue   # Боковая навигация (Figma)
        │   ├── PostItem.vue     # Карточка публикации (Figma)
        │   ├── PostModal.vue    # Анализ — панель справа (Figma)
        │   └── LoadingSpinner.vue
        ├── views/
        │   └── FeedView.vue     # Главная: авторизация + лента
        └── styles/
            └── main.css         # CSS-переменные, анимации
```

---

## Часть 1 — Backend (FastAPI)

### Стек
- **FastAPI** + **asyncio**
- **PostgreSQL 15** (asyncpg — прямые параметризованные запросы)
- **Redis 7** (redis.asyncio)
- **PyJWT** — авторизация
- **Docker + docker-compose**

### Архитектурные решения
- **Dependency Injection** — все зависимости (DB pool, Redis, сервисы) прокидываются через `Depends()`
- **Слои**: API → Service → DB (чистое разделение ответственности)
- **Параметризованные запросы** — все SQL через `$1, $2` (защита от инъекций)
- **Retry при подключении** — бэкенд ждёт готовности PostgreSQL (до 10 попыток)

### Логика кэширования

1. При **создании** публикации → сохраняется в PostgreSQL **и** кэшируется в Redis с TTL 10 минут
2. При **запросе** публикаций:
   - Горячие (< 10 мин) → отдаются из **Redis** (мгновенно)
   - Холодные (> 10 мин) → из **PostgreSQL** с задержкой `await asyncio.sleep(2)` (симуляция нагрузки)
3. Поле `source` в ответе: `"redis"` или `"postgres"`

### API Эндпоинты

#### Пользователи

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| `POST` | `/api/users` | Создать пользователя (возвращает JWT) | — |
| `GET` | `/api/users/{id}/token` | Получить токен по id (для тестирования) | — |
| `PATCH` | `/api/users/me` | Изменить имя | Bearer |
| `DELETE` | `/api/users/me` | Удалить пользователя | Bearer |

#### Публикации

| Метод | Путь | Описание | Auth |
|-------|------|----------|------|
| `POST` | `/api/publications` | Создать публикацию | Bearer |
| `PATCH` | `/api/publications/{id}` | Изменить публикацию | Bearer |
| `DELETE` | `/api/publications/{id}` | Удалить публикацию | Bearer |
| `GET` | `/api/publications/user/{user_id}?page=1&per_page=10` | Список публикаций (пагинация) | Bearer |

#### Примеры запросов

```bash
# Создать пользователя
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Иван"}'

# Ответ: { "user": { "id": 1, ... }, "token": "eyJ..." }

# Создать публикацию
curl -X POST http://localhost:8000/api/publications \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{"title": "Мой пост", "text": "Текст публикации"}'

# Ответ: { "id": 1, ..., "source": "redis" }

# Получить публикации (с пагинацией для infinite scroll)
curl "http://localhost:8000/api/publications/user/1?page=1&per_page=10" \
  -H "Authorization: Bearer <TOKEN>"

# Ответ: { "items": [...], "total": 25, "has_more": true }
```

> Полная интерактивная документация: http://localhost:8000/docs

---

## Часть 2 — Frontend (Vue.js)

### Стек
- **Vue 3** (Composition API, `<script setup>`)
- **Vite 5**
- **Axios** (API-клиент с auto-inject JWT)

### Реализованный функционал

#### Лента публикаций
- Сетка карточек (4 колонки на десктопе, адаптивно)
- Каждая карточка: заголовок, краткий текст, дата, автор, статистика
- Бейджи: тип контента, источник данных (Redis/PostgreSQL)

#### Модальное окно (Analysis)
- Выезжает справа как панель (по макету Figma)
- **Vue `<Transition>`** — анимация slide-right + fade
- Закрытие по клику на оверлей или кнопку ✕
- Содержит: превью, теги, транскрибацию, структуру (таймлайн), хук-фразы, рабочие приёмы, воронку маркетинга, метаданные

#### Infinite Scroll
- Триггер: **500px** до конца страницы
- Новые посты **добавляются** к списку (не перезаписывают)
- Индикатор загрузки (спиннер)
- Автостоп если постов больше нет (`has_more: false`)

#### Вёрстка по Figma
- Страница 1 — **Video Cart**: сайдбар + сетка карточек
- Страница 2 — **Analysis**: панель анализа справа
- Адаптивность: 4 → 3 → 2 → 1 колонка

### Компоненты

| Компонент | Описание |
|-----------|----------|
| `AppSidebar.vue` | Боковая навигация (по макету Figma) |
| `PostItem.vue` | Карточка публикации с бейджами и статистикой |
| `PostModal.vue` | Панель анализа (транскрибация, структура, хуки) |
| `LoadingSpinner.vue` | Индикатор загрузки |
| `FeedView.vue` | Главная страница: авторизация + лента |
| `useInfiniteScroll.js` | Composable для бесконечной прокрутки |

---

## Переменные окружения (.env)

```env
POSTGRES_USER=trendsee
POSTGRES_PASSWORD=trendsee_secret
POSTGRES_DB=trendsee
POSTGRES_HOST=db
POSTGRES_PORT=5432
REDIS_HOST=redis
REDIS_PORT=6379
JWT_SECRET=super-secret-key-change-in-production
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=1440
```
