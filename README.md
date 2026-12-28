# RanobeDays

Веб-платформа для чтения ранобэ: каталог новелл, читалка с настраиваемым оформлением, профиль читателя, закладки, команды переводчиков и уведомления.

Проект состоит из двух частей:

- **Backend** — FastAPI + SQLAlchemy 2 (async) + PostgreSQL (pgvector) + Alembic.
- **Frontend** — Vue 3 + Vite + Tailwind CSS v4, интерфейс в стиле liquid glass.

---

## Содержание

- [Спецификация фронтенда](docs/frontend-spec.md)
- [Возможности](#возможности)
- [Стек](#стек)
- [Быстрый старт через Docker](#быстрый-старт-через-docker)
- [Демо-аккаунты](#демо-аккаунты)
- [Локальная разработка](#локальная-разработка)
- [Проверка качества](#проверка-качества)
- [Структура проекта](#структура-проекта)
- [Основные маршруты фронтенда](#основные-маршруты-фронтенда)
- [API](#api)
- [Дизайн и UI](#дизайн-и-ui)
- [Текущий статус](#текущий-статус)

---

## Возможности

- **Главная страница** — карусель «Выбор редакции» с бесконечным циклом, «Продолжить чтение», последние обновления, популярные новеллы и жанры.
- **Каталог** — поиск, быстрые жанры, сортировка, фильтры в стеклянной выезжающей панели, переключение сетка/список.
- **Страница новеллы** — обложка, метаданные, описание, главы с поиском и сортировкой, команды перевода, похожие новеллы, рейтинг читателей и комментарии.
- **Читалка** — полноэкранный режим, прогресс чтения, навигация по главам, настройки шрифта, размера, ширины и темы (localStorage).
- **Профиль** — статистика чтения, календарь активности, команды, закладки, комментарии, страница настроек.
- **Закладки** — папки, фильтры, сетка/список, настройки видимости.
- **Уведомления** — вкладки «Все / Непрочитанные / Ответы», отметка прочитанного.
- **Адаптивная вёрстка** — отдельные мобильные состояния: нижняя навигация, меню-шторка, bottom sheet фильтров, мобильная читалка.
- **Тёмная и светлая темы**.

---

## Стек

| Слой | Технологии |
| --- | --- |
| Frontend | Vue 3 (Composition API), Vue Router, Vite, Tailwind CSS v4, Vitest |
| Backend | Python 3.14, FastAPI, SQLAlchemy 2 async, Alembic, Pydantic Settings, bcrypt, PyJWT |
| База данных | PostgreSQL 18 + pgvector |
| Инфраструктура | Docker Compose, uv, Makefile, pre-commit, Ruff |

---

## Быстрый старт через Docker

### 1. Подготовить переменные окружения

```bash
cp backend/.env.example backend/.env
# при необходимости отредактируйте пароль и SECRET_KEY
```

Для локального запуска фронтенда вне Docker можно также скопировать:

```bash
cp frontend/.env.example frontend/.env
```

Содержимое `frontend/.env`:

```env
VITE_API_BASE_URL=http://localhost:8080
VITE_APP_TITLE=RanobeDays
```

### 2. Запустить контейнеры

```bash
docker compose up -d --build
```

Будут запущены:

- `db` — PostgreSQL на `localhost:5432`;
- `backend` — FastAPI на `localhost:8080`;
- `frontend` — Vite dev server на `localhost:5173`.

### 3. Применить миграции

```bash
docker compose exec backend uv run alembic upgrade head
```

Или через Makefile:

```bash
make alembic-upgrade
```

### 4. Заполнить базу демо-данными

```bash
docker compose exec backend uv run python -m scripts.seed
```

Или:

```bash
make db-seed
```

После этого откройте:

- приложение — <http://localhost:5173>
- Swagger UI — <http://localhost:8080/docs>

> Если раньше уже поднимался volume с другими данными БД, изменения в `backend/.env` не переприменятся автоматически. Для чистого пересоздания используйте `docker compose down -v` (удалит данные БД).

---

## Демо-аккаунты

`scripts.seed` создаёт три аккаунта:

| Логин | Пароль | Роль |
| --- | --- | --- |
| `seed_reader` | `SeedPassword123!` | Читатель (`COMMON`) |
| `seed_admin` | `SeedPassword123!` | Администратор (`ADMIN`) |
| `seed_author` | `SeedPassword123!` | Менеджер (`MANAGER`) |

Для проверки профиля удобнее всего `seed_reader`.

---

## Локальная разработка

### Frontend

Требуется Node.js `^20.19.0 || >=22.12.0`.

```bash
cd frontend
npm install
npm run dev
```

Дополнительные команды:

```bash
npm run build       # production-сборка
npm run preview     # предпросмотр сборки
npm run lint        # ESLint
npm run test        # Vitest (однократный прогон)
npm run test:watch  # Vitest в watch-режиме
npm run format      # Prettier
```

Vite dev server работает на порту `5173`. При работе в Docker/WSL включён polling.

### Backend

Требуется Python `>=3.14` и [uv](https://docs.astral.sh/uv/).

```bash
cd backend
uv sync
uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8080
```

Для запуска backend нужна доступная PostgreSQL. Удобнее всего поднять её через Docker:

```bash
docker compose up -d db
```

> В `src/config.py` хост БД зашит как `db`, поэтому проще запускать backend в контейнере (`docker compose up -d backend`) или пробрасывать доступное имя хоста.

### Pre-commit

```bash
./setup_dev.sh
```

Устанавливает хуки: `ruff`, `ruff-format`, `codespell`, `pyproject-fmt`, проверки пробелов и EOF.

### Makefile

```bash
make help                 # список целей
make db-up                # поднять БД
make db-seed              # заполнить БД сидом
make alembic-upgrade      # применить миграции
make alembic-migration MESSAGE='add users'
make alembic-downgrade REV=-1
make alembic-current
make alembic-history ARGS='-v'
make alembic-check
```

---

## Проверка качества

### Frontend

```bash
cd frontend
npm run format
npm run build
npm run lint
npm test
```

### Backend

```bash
cd backend
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

---

## Структура проекта

```text
.
├── backend/
│   ├── alembic/                 # миграции Alembic
│   ├── scripts/seed.py          # детерминированные демо-данные
│   ├── src/
│   │   ├── auth/                # вход, регистрация, refresh/logout
│   │   ├── bookmark/            # модели закладок
│   │   ├── category/            # жанры и теги
│   │   ├── chapter/             # главы
│   │   ├── country/             # страны
│   │   ├── language/            # языки
│   │   ├── novel/               # новеллы
│   │   ├── teams/               # команды и участники
│   │   ├── users/               # пользователи и профили
│   │   ├── core/                # БД, базовые сервисы, роутер API
│   │   ├── config.py
│   │   └── main.py
│   ├── tests/
│   ├── Dockerfile
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── api/                 # HTTP-клиент и мапперы
│   │   ├── assets/              # Tailwind, темы, glass-стили
│   │   ├── components/
│   │   │   ├── bookmarks/
│   │   │   ├── cards/
│   │   │   ├── catalog/
│   │   │   ├── chapter/
│   │   │   ├── home/
│   │   │   ├── icons/
│   │   │   ├── layout/
│   │   │   ├── novel/
│   │   │   ├── profile/
│   │   │   ├── shared/
│   │   │   └── ui/
│   │   ├── composables/         # singleton-состояние без Pinia
│   │   ├── constants/
│   │   ├── layouts/
│   │   ├── mocks/
│   │   ├── router/
│   │   ├── utils/
│   │   └── views/
│   ├── Dockerfile
│   ├── vite.config.js
│   └── package.json
├── design/                      # Figma/FigCraft-исходники и экспорт (локально)
├── docker-compose.yaml
├── Makefile
└── README.md
```

---

## Основные маршруты фронтенда

| Маршрут | Назначение |
| --- | --- |
| `/` | Главная |
| `/catalog` | Каталог (поиск через `?search=`, жанры через `?genres=`) |
| `/bookmarks` | Закладки пользователя |
| `/novel/:id` | Страница новеллы |
| `/novel/:id/chapter/:chapterId` | Читалка (отдельный layout без шапки/футера) |
| `/profile` | Профиль (`?tab=bookmarks|comments` — подразделы) |
| `/notifications` | Уведомления |
| `/team/:id` | Страница команды |

---

## API

Базовый префикс: `/api/v1`.

| Группа | Префикс | Назначение |
| --- | --- | --- |
| Auth | `/api/v1/auth` | `/login`, `/register`, `/refresh`, `/logout` (refresh token в HttpOnly cookie) |
| Users | `/api/v1/users` | профиль, список пользователей, обновление профиля |
| Novels | `/api/v1/novel` | список и карточка новеллы |
| Chapters | `/api/v1/chapter` | список и карточка главы |
| Categories | `/api/v1/category` | жанры и теги |
| Languages | `/api/v1/lang` | языки |
| Countries | `/api/v1/country` | страны |
| Teams | `/api/v1/teams` | команды, участники, новеллы команды |

Аутентификация: `Authorization: Bearer <access_token>`; refresh-токен хранится в cookie с `path=/api/v1/auth`.  
Интерактивная документация: `/docs` (Swagger UI) и `/redoc`.

---

## Дизайн и UI

- Стиль: **liquid glass** — полупрозрачные панели, тонкие рамки, blur, мягкие внутренние блики и тени.
- Палитра: `#C4FF61`, `#D3FD79`, `#1B1B1B`, `#FFFFFF`, `#DEDEDE`, `#BFBFBF`, `#8E8E8E`.
- Радиусы: `12 / 14 / 16 / 20 / 24 / 999px`.
- Тёмная тема по умолчанию, светлая — через `data-theme="light"`.
- Общие паттерны вынесены в `frontend/src/assets/main.css` (`.glass-panel`, `.glass-row`, `.glass-control`, `.glass-menu`, `.novel-grid` и т.д.).
- Состояние приложения — модульные singleton-композаблы (`useAuth`, `useBookmarks`, `useProfile`, `useChapterSettings`, …), без Pinia/Vuex.
- Макеты и экспортированные экраны лежат в `design/` (`design/exports/*.png`).

---

## Текущий статус

Полностью работает UI-слой и основные сценарии чтения/каталога через API:

- авторизация (по логину или email), регистрация, refresh access-токена и logout;
- каталог, страница новеллы, главы, все списки с пагинацией;
- поиск, сортировка, фильтры;
- читалка и её настройки;
- профиль: загрузка данных, `readed_chapters`, команды пользователя через `/teams`, обновление никнейма через `PATCH /users/{id}/profile`;
- страница новеллы: команды перевода через `/teams/{id}/novels` и похожие новеллы из реального каталога;
- страницы команд, участников и новелл команды;
- адаптивная и мобильная вёрстка.

Часть разделов пока работает на локальных моках и `localStorage`, потому что для них ещё нет API-эндпоинтов:

- статистика/активность профиля, комментарии и календарь (кроме `readed_chapters` и команд);
- смена email, пароля, аватара и удаление аккаунта;
- закладки и их синхронизация с backend (модели есть, роутера нет);
- уведомления (отметка о прочтении);
- рейтинги, оценки и комментарии новелл;
- фильтры контента профиля (18+, скрытые жанры/теги).

Тесты фронтенда: Vitest (`36` тестов). Backend-тесты покрывают auth, users, novels, chapters, categories, languages, countries, teams, авторизацию и валидацию запросов.
