# Client Requests API

Учебный проект для лабораторных работ по дисциплине «Тестирование и оценка качества систем».
Проект реализован на FastAPI и демонстрирует разработку веб-приложения, unit-тестирование,
упаковку в Docker и пример развёртывания.

## Предметная Область

Система предназначена для учёта клиентов и их заявок в учебном подразделении.
Пользователь может создавать карточки клиентов, регистрировать заявки, менять статус
заявок и фильтровать данные.

## Технологии

- Python 3.12
- FastAPI
- SQLAlchemy
- SQLite
- Pytest
- Docker и Docker Compose
- Ansible
- Azure Pipelines как пример TFS/CI pipeline

## Локальный Запуск

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API будет доступен по адресу `http://127.0.0.1:8000`.
Демонстрационный фронт: `http://127.0.0.1:8000/`.
Swagger UI: `http://127.0.0.1:8000/docs`.

## Запуск Тестов

```bash
pytest
```

## Запуск В Docker

```bash
cp .env.example .env
docker compose build
docker compose up -d
```

Проверка работоспособности:

```bash
curl http://127.0.0.1:8000/health
```

Ручной запуск тестов внутри контейнера:

```bash
docker compose exec api pytest
```

## Основные Endpoints

- `GET /health` - проверка работоспособности сервиса.
- `GET /` - простой демонстрационный фронт для показа проекта.
- `POST /clients` - создание клиента.
- `GET /clients` - список клиентов, поддерживает фильтр `group_name`.
- `GET /clients/{client_id}` - получение клиента.
- `PATCH /clients/{client_id}` - обновление клиента.
- `DELETE /clients/{client_id}` - удаление клиента.
- `POST /requests` - создание заявки.
- `GET /requests` - список заявок, поддерживает фильтры `status_filter` и `client_id`.
- `GET /requests/{request_id}` - получение заявки.
- `PATCH /requests/{request_id}` - обновление заявки.
- `DELETE /requests/{request_id}` - удаление заявки.

## Отчёты По Лабораторным

- `docs/lab1.md` - выбор предметной области и реализация проекта.
- `docs/lab2.md` - программа и методика испытаний, unit-тесты.
- `docs/lab3.md` - Dockerfile, docker-compose, сборка и образ.
- `docs/lab4.md` - развёртывание, Ansible, pipeline и тесты в контейнере.
