# Aplicación de Gestión Financiera

Esta es una aplicación de backend para la gestión financiera personal, desarrollada con FastAPI y MySQL.

## Características

- Gestión de transacciones
- Seguimiento de préstamos
- Manejo de deudas programadas
- Categorización de gastos e ingresos

## Requisitos

- Python 3.10+
- FastAPI
- SQLAlchemy
- MySQL 5.7+ o MariaDB 10.2+
- PyMySQL (como driver de MySQL para SQLAlchemy)

## Instalación

1. Clona este repositorio:
   ```
   git clone https://github.com/tu-usuario/tu-repo.git
   cd tu-repo
   ```

2. Crea un entorno virtual y actívalo:
   ```
   python -m venv .venv
   source .venv/bin/activate  # En Windows usa `.venv\Scripts\activate`
   ```

3. Instala las dependencias:
   ```
   pip install -r backend/requirements.txt
   ```

4. Configura las variables de entorno:
   ```
   cp backend/.env.example backend/.env
   ```
   Edita el archivo `.env` con tus configuraciones, incluyendo los detalles de conexión a MySQL.

5. Configuración de MySQL:
   - Asegúrate de tener MySQL instalado y en ejecución.
   - Crea una base de datos para el proyecto:
     ```
     mysql -u root -p
     CREATE DATABASE nombre_de_tu_bd;
     ```

## Uso

Para iniciar el servidor de desarrollo:

```
cd backend
uvicorn app.main:app --reload
```

El servidor estará disponible en `http://localhost:8000`.

## Documentación de la API

Una vez que el servidor esté en funcionamiento, puedes acceder a la documentación interactiva de la API en:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Estructura del Proyecto

```
backend/
├── app/
│   ├── models/
│   ├── routers/
│   ├── main.py
│   └── database.py
├── .env
├── Dockerfile
├── requirements.txt
└── test.py
```

## Desarrollo

### Pruebas

Para ejecutar las pruebas:

```
python -m pytest backend/test.py
```

### Docker

Para construir y ejecutar la aplicación usando Docker:

```
docker-compose up --build
```

Asegúrate de que tu `docker-compose.yml` incluya un servicio de MySQL junto con tu aplicación.

## Gestión de la Base de Datos

### Migraciones

Si estás utilizando Alembic para las migraciones de la base de datos:

1. Inicializa Alembic (si aún no lo has hecho):
   ```
   alembic init alembic
   ```

2. Crea una nueva migración:
   ```
   alembic revision --autogenerate -m "Descripción de los cambios"
   ```

3. Aplica las migraciones:
   ```
   alembic upgrade head
   ```

### Respaldo de la Base de Datos

Para hacer un respaldo de tu base de datos MySQL:

```
mysqldump -u tu_usuario -p nombre_de_tu_bd > backup.sql
```

Para restaurar desde un respaldo:

```
mysql -u tu_usuario -p nombre_de_tu_bd < backup.sql
```

## Contribuir

Las contribuciones son bienvenidas. Por favor, abre un issue para discutir cambios mayores antes de crear un pull request.
