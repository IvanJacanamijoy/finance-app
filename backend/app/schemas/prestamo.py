from pydantic import BaseModel
from datetime import date
from typing import Optional

class PrestamoBase(BaseModel):
    nombre: str
    valor_total: float
    valor_cuota: float
    fecha_inicio: date
    periodo: str  # "mensual", "quincenal", etc.
    duracion: int
    saldo_restante: float
    cuotas_pagadas: int
    entidad: Optional[str] = None  # Banco, persona, etc.

class PrestamoCreate(PrestamoBase):
    pass

class Prestamo(PrestamoBase):
    id: int

    class Config:
        from_attributes = True

