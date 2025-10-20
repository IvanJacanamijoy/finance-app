from pydantic import BaseModel
from datetime import date

class DeudaProgramadaBase(BaseModel):
    nombre: str
    valor_total: float
    valor_cuota: float
    fecha_inicio: date
    periodo: str
    duracion: int
    saldo_restante: float
    cuotas_pagadas: int

class DeudaProgramadaCreate(DeudaProgramadaBase):
    pass

class DeudaProgramada(DeudaProgramadaBase):
    id: int

    class Config:
        from_attributes = True

