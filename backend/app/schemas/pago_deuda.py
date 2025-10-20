from pydantic import BaseModel
from datetime import date
from typing import Optional

class PagoDeudaBase(BaseModel):
    deuda_id: int
    valor_pago: float
    fecha_pago: date
    tipo_pago: str  # "cuota" o "abono"
    transaccion_id: Optional[int] = None

class PagoDeudaCreate(PagoDeudaBase):
    pass

class PagoDeuda(PagoDeudaBase):
    id: int

    class Config:
        from_attributes = True

