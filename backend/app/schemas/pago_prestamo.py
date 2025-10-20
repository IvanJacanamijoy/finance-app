from pydantic import BaseModel
from datetime import date
from typing import Optional

class PagoPrestamoBase(BaseModel):
    prestamo_id: int
    valor_pago: float
    fecha_pago: date
    tipo_pago: str  # "cuota" o "abono"
    transaccion_id: Optional[int] = None

class PagoPrestamoCreate(PagoPrestamoBase):
    pass

class PagoPrestamo(PagoPrestamoBase):
    id: int

    class Config:
        from_attributes = True

