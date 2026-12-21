# Event API

REST API для управления мероприятиями и регистрациями пользователей.

## Tech Stack

- **Python** — основной язык разработки.
- **FastAPI** — REST API.
- **PostgreSQL** — база данных.
- **SQLAlchemy** — ORM.
- **Alembic** — миграции БД.
- **Pydantic** — валидация данных.
- **JWT** — аутентификация.
- **Passlib** — хеширование паролей.
- **Pytest / HTTPX** — тестирование API.

## Implemented Features

**Authentication and Users**
- Регистрация пользователей.
- Аутентификация через JWT.
- Хеширование паролей.
- Получение данных текущего пользователя.
- Защита эндпоинтов.

**Events**
- Создание, получение, обновление и удаление мероприятий.
- Привязка мероприятий к создателям.
- Проверка прав доступа при изменении и удалении.
- Валидация дат и вместимости.
- Фильтрация и пагинация.

**Registrations**
- Регистрация пользователей на мероприятия.
- Получение списков регистраций.
- Отмена регистрации.
- Проверка существования пользователя и мероприятия.
- Защита от повторной регистрации.
- Контроль вместимости мероприятий.

## Project Structure

```text
event-api/
├── main.py
├── database.py
├── models/
├── schemas/
├── routes/
├── services/
├── migrations/
├── tests/
├── alembic.ini
├── requirements.txt
└── .gitignore
```

## Setup

**1. Clone repository**

```bash
git clone <repository-url>
cd event-api
```

**2. Create virtual environment**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create `.env` in the project root:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/event_db
SECRET_KEY=your_secret_key
```

**5. Apply database migrations**

```bash
alembic upgrade head
```

**6. Run application**

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the application:

- Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI: `http://127.0.0.1:8000/openapi.json`

## Testing

```bash
pytest
```
