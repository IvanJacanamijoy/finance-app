from pydantic import BaseModel
from datetime import date
from typing import Optional

class TransaccionBase(BaseModel):
    nombre: str
    valor: float
    tipo: str  # "ingreso" o "gasto"
    fecha: date
    categoria_id: int
    fuente_id: Optional[int] = None
    nota: Optional[str] = None

class TransaccionCreate(TransaccionBase):
    pass

class Transaccion(TransaccionBase):
    id: int

    class Config:
        from_attributes = True

