from sqlalchemy.orm import Session
from app import models, schemas
from typing import List, Optional


def obtener_todas_peliculas(sesion_bd: Session) -> List[models.PeliculaSerie]:
    """Obtiene todas las películas y series de la base de datos."""
    return sesion_bd.query(models.PeliculaSerie).all()


def buscar_pelicula_por_id(sesion_bd: Session, id_contenido: int) -> Optional[models.PeliculaSerie]:
    """Obtiene una película/serie específica por su ID."""
    return sesion_bd.query(models.PeliculaSerie).filter(models.PeliculaSerie.id_pelicula == id_contenido).first()


def crear_nueva_pelicula(sesion_bd: Session, datos_pelicula: schemas.CrearPeliculaSerie) -> models.PeliculaSerie:
    """Crea una nueva película/serie en la base de datos."""
    nueva_entrada = models.PeliculaSerie(**datos_pelicula.model_dump())
    sesion_bd.add(nueva_entrada)
    sesion_bd.commit()
    sesion_bd.refresh(nueva_entrada)
    return nueva_entrada


def modificar_pelicula_existente(sesion_bd: Session, id_contenido: int, datos_actualizados: schemas.ActualizarPeliculaSerie) -> Optional[models.PeliculaSerie]:
    """Actualiza una película/serie existente."""
    pelicula_encontrada = buscar_pelicula_por_id(sesion_bd, id_contenido)
    if not pelicula_encontrada:
        return None
    
    datos_para_actualizar = datos_actualizados.model_dump()
    for campo, valor_nuevo in datos_para_actualizar.items():
        setattr(pelicula_encontrada, campo, valor_nuevo)
    
    sesion_bd.commit()
    sesion_bd.refresh(pelicula_encontrada)
    return pelicula_encontrada


def eliminar_pelicula_registro(sesion_bd: Session, id_contenido: int) -> bool:
    """Elimina una película/serie por su ID."""
    pelicula_encontrada = buscar_pelicula_por_id(sesion_bd, id_contenido)
    if not pelicula_encontrada:
        return False
    
    sesion_bd.delete(pelicula_encontrada)
    sesion_bd.commit()
    return True
