from sqlalchemy import Column, Integer, Float, Date, ForeignKey, String
from app.database import Base

class PagoPrestamo(Base):
    __tablename__ = "pagos_prestamo"

    id = Column(Integer, primary_key=True, index=True)
    prestamo_id = Column(Integer, ForeignKey("prestamos.id"), nullable=False)
    valor_pago = Column(Float, nullable=False)
    fecha_pago = Column(Date, nullable=False)
    tipo_pago = Column(String(20), nullable=False)  # "cuota" o "abono"
    transaccion_id = Column(Integer, ForeignKey("transacciones.id"), nullable=True)
