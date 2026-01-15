## REST-сервис для управления заявками на выплату средств. 

## Особенности
- Асинхронная обработка заявок с использованием Celery
- API-эндпоинты:
   - ```GET /api/payouts/``` — список заявок
   - ```GET /api/payouts/{id}/``` — получение заявки по идентификатору
   - ```POST /api/payouts/``` — создание новой заявки
   - ```PATCH /api/payouts/{id}/``` — частичное обновление заявки (прежде всего — статуса)
   - ```DELETE /api/payouts/{id}/``` — удаление заявки

## Stack
- Backend: Python, Django, Django REST Framework
- Async tasks: Celery + Redis
- Database: PostgreSQL
- Dependency manager: Poetry
- Containerization: Docker, Docker Compose

## Установка
1. Клонируем репозиторий:
   ```
   https://github.com/AKamysheva/Payment_service.git
   ```

2. Создаем .env file (пример ниже)
3. Build and start the Containers:
   ```
   docker build -t payment_service .
   docker-compose up -d
   ```
.env File Example
```
SECRET_KEY=mysecretkey
DEBUG=True
POSTGRES_DB=mydatabase
POSTGRES_USER=myuser
POSTGRES_PASSWORD=mypassword
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

API доступен по адресу — ```http://localhost:8050/```
   