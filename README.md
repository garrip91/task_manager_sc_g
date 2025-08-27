# Task Manager API

REST‑сервис управления задачами на **FastAPI + SQLAlchemy + PostgreSQL**.  
Есть миграции (Alembic), сиды, полноценный Docker‑пайплайн и тесты (pytest).

---

## Стек технологий
- Python 3.12
- FastAPI
- SQLAlchemy + Alembic
- PostgreSQL
- Docker, docker-compose
- pytest
- ruff / black (код‑стайл)

---

## Установка и запуск локально

1. Запусти Postgres через docker‑compose (порт 5433 проброшен наружу):
   ```bash
   docker compose up -d db
   ```

2. Установи зависимости:
   ```bash
   pip install -r requirements.txt
   ```

3. Примени миграции:
   ```bash
   alembic revision --autogenerate -m "init"
   alembic upgrade head
   ```

4. Запусти API локально:
   ```bash
   uvicorn src.main:app --reload
   ```
   Приложение будет доступно по адресу → [http://localhost:8000](http://localhost:8000)

---

## Запуск в Docker

Сборка и запуск сервисов (API + PostgreSQL):
```bash
docker compose up --build
```
- API будет доступно по → [http://localhost:4000](http://localhost:4000)  
- База будет доступна на `localhost:5433`

Проверка сидов:
```bash
curl http://localhost:4000/tasks
```

---

## Тестирование

Локально:
```bash
pytest -v
```

В Docker (использует отдельный test-db):
```bash
make test-docker
```

---

## Alembic команды

Создать миграцию:
```bash
alembic revision --autogenerate -m "..."
```

Накатить миграции:
```bash
alembic upgrade head
```

---

## Код-стайл

Проверка и автоисправление:
```bash
ruff check . --fix
black .
```

---

## Полезные команды

Зайти в базу из контейнера **db**:
```bash
docker exec -it task_manager-db-1 psql -U taskuser -d taskdb
```

Зайти в базу из контейнера **api**, подключившись по сети:
```bash
docker exec -it task_api psql -h db -U taskuser -d taskdb -c "SELECT count(*) FROM tasks;"
```
