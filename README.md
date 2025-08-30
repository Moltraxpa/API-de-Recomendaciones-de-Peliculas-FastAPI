# API de Recomendaciones de Películas y Series 🎬

Una API RESTful desarrollada con FastAPI para gestionar recomendaciones de películas y series. Permite a los usuarios crear, leer, actualizar y eliminar recomendaciones con información detallada sobre contenido audiovisual.

## 🚀 Características

- **API RESTful completa** con operaciones CRUD
- **Base de datos PostgreSQL** para persistencia de datos
- **Documentación automática** con Swagger UI y ReDoc
- **Validación de datos** con Pydantic
- **Containerización** con Docker y Docker Compose
- **Arquitectura modular** siguiendo mejores prácticas

## 📋 Requisitos Previos

- Python 3.11+
- Docker y Docker Compose
- PostgreSQL (si ejecutas sin Docker)

## 🛠️ Instalación y Configuración

### Opción 1: Con Docker (Recomendado)

1. **Clona el repositorio:**
   ```bash
   git clone <url-del-repositorio>
   cd taller_fastapi
   ```

2. **Ejecuta con Docker Compose:**
   ```bash
   docker-compose up --build
   ```

3. **Accede a la aplicación:**
   - API: http://localhost:8000
   - Documentación Swagger: http://localhost:8000/docs
   - Documentación ReDoc: http://localhost:8000/redoc

### Opción 2: Desarrollo Local

1. **Crea un entorno virtual:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # En Windows
   # source venv/bin/activate  # En Linux/Mac
   ```

2. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configura PostgreSQL:**
   - Crea una base de datos llamada `recomendaciones_db`
   - Configura las variables de entorno según sea necesario

4. **Ejecuta la aplicación:**
   ```bash
   uvicorn app.main:aplicacion --reload
   ```

## 🗂️ Estructura del Proyecto

```
taller_fastapi/
├── app/
│   ├── __init__.py          # Inicialización del paquete
│   ├── main.py              # Punto de entrada de la aplicación
│   ├── models.py            # Modelos de SQLAlchemy
│   ├── schemas.py           # Esquemas de Pydantic
│   ├── crud.py              # Operaciones de base de datos
│   └── database.py          # Configuración de base de datos
├── docker-compose.yml       # Configuración de servicios
├── Dockerfile              # Imagen de la aplicación
├── requirements.txt        # Dependencias de Python
└── README.md               # Este archivo
```

## 📚 Endpoints de la API

### Obtener mensaje de bienvenida
```http
GET /
```

### Listar todas las recomendaciones
```http
GET /recomendaciones
```

### Crear nueva recomendación
```http
POST /recomendaciones
Content-Type: application/json

{
  "nombre_titulo": "Inception",
  "categoria_genero": "Ciencia Ficción",
  "calificacion_usuario": 9,
  "opinion_personal": "Película increíble con efectos visuales impresionantes",
  "ya_fue_vista": true
}
```

### Obtener recomendación específica
```http
GET /recomendaciones/{id}
```

### Actualizar recomendación
```http
PUT /recomendaciones/{id}
Content-Type: application/json

{
  "nombre_titulo": "Inception",
  "categoria_genero": "Ciencia Ficción",
  "calificacion_usuario": 10,
  "opinion_personal": "Una obra maestra del cine",
  "ya_fue_vista": true
}
```

### Eliminar recomendación
```http
DELETE /recomendaciones/{id}
```

## 📊 Modelo de Datos

### Recomendación
- `id_pelicula`: ID único (entero, autoincremental)
- `nombre_titulo`: Título de la película/serie (string, requerido)
- `categoria_genero`: Género (string, requerido)
- `calificacion_usuario`: Calificación del 1-10 (entero, requerido)
- `opinion_personal`: Comentario personal (string, requerido)
- `ya_fue_vista`: Si ya fue vista (booleano, por defecto false)

## 🔧 Tecnologías Utilizadas

- **[FastAPI](https://fastapi.tiangolo.com/)** - Framework web moderno y rápido
- **[SQLAlchemy](https://www.sqlalchemy.org/)** - ORM para Python
- **[Pydantic](https://pydantic-docs.helpmanual.io/)** - Validación de datos
- **[PostgreSQL](https://www.postgresql.org/)** - Base de datos relacional
- **[Docker](https://www.docker.com/)** - Containerización
- **[Uvicorn](https://www.uvicorn.org/)** - Servidor ASGI

## 🧪 Ejemplos de Uso

### Crear una recomendación
```bash
curl -X POST "http://localhost:8000/recomendaciones" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre_titulo": "Breaking Bad",
    "categoria_genero": "Drama",
    "calificacion_usuario": 10,
    "opinion_personal": "Una de las mejores series de todos los tiempos",
    "ya_fue_vista": true
  }'
```

### Obtener todas las recomendaciones
```bash
curl -X GET "http://localhost:8000/recomendaciones"
```

## 🐳 Docker

El proyecto incluye configuración completa de Docker:

- **Base de datos PostgreSQL** con persistencia de datos
- **API FastAPI** con recarga automática en desarrollo
- **Health checks** para asegurar la disponibilidad de servicios
- **Variables de entorno** configuradas automáticamente

## 📝 Documentación de la API

Una vez que la aplicación esté ejecutándose, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

Estas interfaces proporcionan documentación interactiva donde puedes probar todos los endpoints directamente desde el navegador.

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-caracteristica`)
3. Commit tus cambios (`git commit -am 'Añade nueva característica'`)
4. Push a la rama (`git push origin feature/nueva-caracteristica`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la [Licencia MIT](LICENSE).

## 👥 Autor

Desarrollado como parte de un taller de FastAPI.

---

**¡Disfruta gestionando tus recomendaciones de películas y series!** 🍿