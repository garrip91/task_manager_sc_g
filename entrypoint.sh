#!/bin/bash
set -e

echo "Ждём Postgres..."
until pg_isready -h db -U taskuser; do
  sleep 2
done
echo "Postgres доступен."

echo "Применяем миграции Alembic..."
alembic upgrade head

echo "Наполняем БД начальными данными..."
psql postgresql://taskuser:taskpass@db:5432/taskdb -f seed.sql

echo "Запускаем приложение..."
exec uvicorn src.main:app --host 0.0.0.0 --port 8000
