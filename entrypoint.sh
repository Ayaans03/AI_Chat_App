#!/bin/sh
set -e

echo "Running database migrations..."
alembic upgrade head

echo "Seeding initial admin user..."
python -m app.scripts.seed_admin

echo "Starting application..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000