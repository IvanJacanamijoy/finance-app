from sqlalchemy import Column, Integer, String, Float, Date
from app.database import Base

class Prestamo(Base):
    __tablename__ = "prestamos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    valor_total = Column(Float, nullable=False)
    valor_cuota = Column(Float, nullable=False)
    fecha_inicio = Column(Date, nullable=False)
    periodo = Column(String(20), nullable=False)  # "mensual", "quincenal", etc.
    duracion = Column(Integer, nullable=False)
    saldo_restante = Column(Float, nullable=False)
    cuotas_pagadas = Column(Integer, default=0)
    entidad = Column(String(100), nullable=True)  # Banco, persona, etc.
