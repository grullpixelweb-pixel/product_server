# Product Server (Python + SQLModel)

Este proyecto es un servidor de productos completo que incluye una base de datos SQLite, migraciones, un módulo ETL y una API REST con FastAPI.

> **Nota sobre Drizzle ORM:** Drizzle ORM es una herramienta exclusiva para el ecosistema TypeScript/Node.js. Para este proyecto en Python, hemos utilizado **SQLModel**, que es la alternativa moderna y recomendada para FastAPI, ofreciendo una experiencia similar de tipado fuerte y simplicidad.

## Requisitos

- Python 3.9+
- pip
- Docker y Docker Compose (opcional, para despliegue en contenedores)

## Instalación

1. Clona el repositorio (o accede a la carpeta del proyecto).
2. Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Estructura del Proyecto

- `app.py`: Servidor FastAPI con los endpoints requeridos.
- `schema.py`: Definición del modelo `Product` y configuración de la base de datos.
- `etl.py`: Módulo para extraer, transformar y cargar datos desde un CSV.
- `data/`: Carpeta que contiene el CSV de origen y la base de datos SQLite.
- `migrations/`: Archivos de configuración para migraciones seguras con Alembic.

## Migraciones

Para inicializar la base de datos de forma segura:

1. Genera la primera migración:
   ```bash
   alembic revision --autogenerate -m "Initial migration"
   ```
2. Aplica la migración:
   ```bash
   alembic upgrade head
   ```

## Módulo ETL

El módulo ETL procesa el archivo `data/products.csv`, normaliza los datos y los carga en la base de datos.

Para ejecutar el ETL:
```bash
python etl.py
```

## Servidor FastAPI

El servidor expone los siguientes endpoints:

- `GET /products`: Lista todos los productos.
- `GET /products/{id}`: Obtiene un producto específico.
- `POST /products`: Añade un producto manualmente.

Para iniciar el servidor:
```bash
python app.py
```
O usando uvicorn directamente:
```bash
uvicorn app:app --reload
```

## Ejecución con Docker

Si prefieres usar Docker, no necesitas instalar Python localmente:

1. **Construir e iniciar los contenedores**:
   ```bash
   docker-compose up --build
   ```
   Esto ejecutará automáticamente el proceso ETL y levantará el servidor en `http://localhost:8000`.

2. **Detener el servicio**:
   ```bash
   docker-compose down
   ```

## Ejemplo de uso (POST)

```json
{
  "name": "Mechanical Keyboard",
  "price": 99.99,
  "category": "Peripherals",
  "stock": 15
}
```
