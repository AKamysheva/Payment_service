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
3. Устанавливаем зависимости
   ```
   poetry install
   ```
4. Build and start the Containers:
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

## Использование Makefile

В проекте есть Makefile с основными командами для удобного запуска:

- `make install` — установка зависимостей
- `make migrations` — создание миграций
- `make migrate` — применение миграций
- `make run` — запуск сервера
- `make celery` — запуск Celery worker
- `make test` — запуск тестов

API доступен по адресу — ```http://localhost:8050/```

## Деплой проекта
Для деплоя проекта потребуется:
- Сервер с установленной ОС (например, Ubuntu или другая Linux-система)
- Установка необходимых утилит
- Установка Docker и Docker Compose
- Клонирование проекта на сервер
- Создание и настройка .env
- Запуск всех необходимых сервисов (PostgreSQL, Redis, Django, Celery) в Docker-контейнерах
- Установка и настройка Nginx для проксирования запросов к Django и раздачи статических файлов
- Сбор статических файлов Django командой collectstatic для их отдачи через Nginx
- Получение и установка SSL-сертификата на сервер для обеспечения HTTPS
