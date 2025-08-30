from pydantic import BaseModel, Field
from typing import Optional


class EsquemaPeliculaBase(BaseModel):
    """Esquema base para validar datos de película/serie."""
    nombre_titulo: str = Field(..., min_length=1, max_length=200, description="Título de la película o serie")
    categoria_genero: str = Field(..., min_length=1, max_length=100, description="Género de la película/serie")
    calificacion_usuario: int = Field(..., ge=1, le=10, description="Calificación del 1 al 10")
    opinion_personal: str = Field(..., min_length=1, max_length=500, description="Opinión o reseña")
    ya_fue_vista: bool = Field(default=False, description="Si ya fue vista")


class CrearPeliculaSerie(EsquemaPeliculaBase):
    """Esquema para crear una nueva recomendación."""
    pass


class ActualizarPeliculaSerie(EsquemaPeliculaBase):
    """Esquema para actualizar una recomendación existente."""
    pass


class RespuestaPeliculaSerie(EsquemaPeliculaBase):
    """Esquema de respuesta que incluye el ID generado."""
    id_pelicula: int

    class Config:
        from_attributes = True
