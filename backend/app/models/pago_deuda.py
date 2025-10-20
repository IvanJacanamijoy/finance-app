from sqlalchemy import Column, Integer, Float, Date, ForeignKey, String
from app.database import Base

class PagoDeuda(Base):
    __tablename__ = "pagos_deuda"

    id = Column(Integer, primary_key=True, index=True)
    deuda_id = Column(Integer, ForeignKey("deudas_programadas.id"), nullable=False)
    valor_pago = Column(Float, nullable=False)
    fecha_pago = Column(Date, nullable=False)
    tipo_pago = Column(String(20), nullable=False)  # "cuota" o "abono"
    transaccion_id = Column(Integer, ForeignKey("transacciones.id"), nullable=True)
