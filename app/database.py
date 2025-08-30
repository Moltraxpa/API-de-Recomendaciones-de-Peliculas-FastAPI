from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

URL_CONEXION_BD = os.getenv("DATABASE_URL", "postgresql://usuario:password@localhost:5432/recomendaciones_db")

motor_bd = create_engine(URL_CONEXION_BD)
SesionLocal = sessionmaker(autocommit=False, autoflush=False, bind=motor_bd)

BaseModelo = declarative_base()


def obtener_sesion_bd():
    """Crea y retorna una sesión de base de datos."""
    sesion_bd = SesionLocal()
    try:
        yield sesion_bd
    finally:
        sesion_bd.close()
