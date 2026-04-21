#!/bin/bash

echo "Esperando a que la base de datos esté lista..."

# Opcional: Ejecutar migraciones si se usa Alembic
# alembic upgrade head

echo "Ejecutando proceso ETL..."
python etl.py

echo "Iniciando servidor FastAPI..."
uvicorn app:app --host 0.0.0.0 --port 8000
