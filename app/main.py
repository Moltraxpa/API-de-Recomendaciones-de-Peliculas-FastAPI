from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database import motor_bd, obtener_sesion_bd
from app import models, schemas, crud

# Crear las tablas en la base de datos
models.BaseModelo.metadata.create_all(bind=motor_bd)

aplicacion = FastAPI(
    title="API de Recomendaciones",
    description="API RESTful para gestionar recomendaciones de películas y series",
    version="1.0.0"
)


@aplicacion.get("/")
def mensaje_inicio():
    """Endpoint de bienvenida."""
    return {"mensaje": "¡Bienvenido a la API de Recomendaciones de Películas y Series!"}


@aplicacion.get("/recomendaciones", response_model=List[schemas.RespuestaPeliculaSerie])
def listar_todas_recomendaciones(sesion_bd: Session = Depends(obtener_sesion_bd)):
    """Obtiene todas las recomendaciones."""
    lista_peliculas = crud.obtener_todas_peliculas(sesion_bd)
    return lista_peliculas


@aplicacion.post("/recomendaciones", response_model=schemas.RespuestaPeliculaSerie, status_code=201)
def agregar_nueva_recomendacion(
    datos_nuevos: schemas.CrearPeliculaSerie,
    sesion_bd: Session = Depends(obtener_sesion_bd)
):
    """Crea una nueva recomendación."""
    pelicula_creada = crud.crear_nueva_pelicula(sesion_bd, datos_nuevos)
    return pelicula_creada


@aplicacion.get("/recomendaciones/{id_contenido}", response_model=schemas.RespuestaPeliculaSerie)
def obtener_recomendacion_especifica(
    id_contenido: int,
    sesion_bd: Session = Depends(obtener_sesion_bd)
):
    """Obtiene una recomendación específica por su ID."""
    pelicula_encontrada = crud.buscar_pelicula_por_id(sesion_bd, id_contenido)
    if not pelicula_encontrada:
        raise HTTPException(
            status_code=404,
            detail=f"Recomendación con ID {id_contenido} no encontrada"
        )
    return pelicula_encontrada


@aplicacion.put("/recomendaciones/{id_contenido}", response_model=schemas.RespuestaPeliculaSerie)
def actualizar_recomendacion_existente(
    id_contenido: int,
    datos_actualizacion: schemas.ActualizarPeliculaSerie,
    sesion_bd: Session = Depends(obtener_sesion_bd)
):
    """Actualiza una recomendación existente."""
    pelicula_modificada = crud.modificar_pelicula_existente(sesion_bd, id_contenido, datos_actualizacion)
    if not pelicula_modificada:
        raise HTTPException(
            status_code=404,
            detail=f"Recomendación con ID {id_contenido} no encontrada"
        )
    return pelicula_modificada


@aplicacion.delete("/recomendaciones/{id_contenido}", status_code=204)
def borrar_recomendacion(
    id_contenido: int,
    sesion_bd: Session = Depends(obtener_sesion_bd)
):
    """Elimina una recomendación por su ID."""
    fue_eliminada = crud.eliminar_pelicula_registro(sesion_bd, id_contenido)
    if not fue_eliminada:
        raise HTTPException(
            status_code=404,
            detail=f"Recomendación con ID {id_contenido} no encontrada"
        )
