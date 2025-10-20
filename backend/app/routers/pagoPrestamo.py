from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.models.pago_prestamo import PagoPrestamo as PagoModel
from app.schemas.pago_prestamo import PagoPrestamoCreate, PagoPrestamo

router = APIRouter(prefix="/pagos-prestamo", tags=["Pagos de Préstamo"])

# Obtener todos los pagos de préstamo
@router.get("/", response_model=list[PagoPrestamo])
def listar_pagos(db: Session = Depends(get_db)):
    try:
        return db.query(PagoModel).all()
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al consultar pagos de préstamo")

# Obtener un pago por ID
@router.get("/{pago_id}", response_model=PagoPrestamo)
def obtener_pago(pago_id: int, db: Session = Depends(get_db)):
    if pago_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    pago = db.query(PagoModel).filter_by(id=pago_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago de préstamo no encontrado")
    return pago

# Crear un nuevo pago de préstamo
@router.post("/", response_model=PagoPrestamo)
def crear_pago(datos: PagoPrestamoCreate, db: Session = Depends(get_db)):
    try:
        nuevo = PagoModel(**datos.dict())
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return nuevo
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al registrar el pago de préstamo")

# Actualizar un pago existente
@router.put("/{pago_id}", response_model=PagoPrestamo)
def actualizar_pago(pago_id: int, datos: PagoPrestamoCreate, db: Session = Depends(get_db)):
    if pago_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    pago = db.query(PagoModel).filter_by(id=pago_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago de préstamo no encontrado")

    try:
        for campo, valor in datos.dict().items():
            setattr(pago, campo, valor)
        db.commit()
        db.refresh(pago)
        return pago
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar el pago de préstamo")

# Eliminar un pago de préstamo
@router.delete("/{pago_id}")
def eliminar_pago(pago_id: int, db: Session = Depends(get_db)):
    if pago_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    pago = db.query(PagoModel).filter_by(id=pago_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago de préstamo no encontrado")

    try:
        db.delete(pago)
        db.commit()
        return {"mensaje": "Pago de préstamo eliminado correctamente"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar el pago de préstamo")
