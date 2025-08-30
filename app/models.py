from sqlalchemy import Column, Integer, String, Boolean
from app.database import BaseModelo


class PeliculaSerie(BaseModelo):
    """Modelo de base de datos para representar una recomendación de película/serie."""
    
    __tablename__ = "recomendaciones"

    id_pelicula = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nombre_titulo = Column(String, nullable=False, index=True)
    categoria_genero = Column(String, nullable=False)
    calificacion_usuario = Column(Integer, nullable=False)
    opinion_personal = Column(String, nullable=False)
    ya_fue_vista = Column(Boolean, default=False, nullable=False)
