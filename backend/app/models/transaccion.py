from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from app.database import Base

class Transaccion(Base):
    __tablename__ = "transacciones"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    valor = Column(Float, nullable=False)
    tipo = Column(String(20), nullable=False)  # "ingreso" o "gasto"
    fecha = Column(Date, nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=False)
    fuente_id = Column(Integer, nullable=True)  # Puede ser deuda o préstamo
    nota = Column(String(255), nullable=True)
