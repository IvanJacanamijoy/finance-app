from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.models.pago_deuda import PagoDeuda as PagoModel
from app.schemas.pago_deuda import PagoDeudaCreate, PagoDeuda

router = APIRouter(
    prefix="/pagos-deuda",
    tags=["Pagos de Deuda"]
)

# Obtener todos los pagos de deuda
@router.get("/", response_model=list[PagoDeuda])
def listar_pagos(db: Session = Depends(get_db)):
    try:
        return db.query(PagoModel).all()
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al consultar pagos de deuda")

# Obtener un pago por ID
@router.get("/{pago_id}", response_model=PagoDeuda)
def obtener_pago(pago_id: int, db: Session = Depends(get_db)):
    if pago_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    pago = db.query(PagoModel).filter_by(id=pago_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago de deuda no encontrado")
    return pago

# Crear un nuevo pago de deuda
@router.post("/", response_model=PagoDeuda)
def crear_pago(datos: PagoDeudaCreate, db: Session = Depends(get_db)):
    try:
        nuevo = PagoModel(**datos.dict())
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return nuevo
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al registrar el pago de deuda")

# Actualizar un pago existente
@router.put("/{pago_id}", response_model=PagoDeuda)
def actualizar_pago(pago_id: int, datos: PagoDeudaCreate, db: Session = Depends(get_db)):
    if pago_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    pago = db.query(PagoModel).filter_by(id=pago_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago de deuda no encontrado")

    try:
        for campo, valor in datos.dict().items():
            setattr(pago, campo, valor)
        db.commit()
        db.refresh(pago)
        return pago
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar el pago de deuda")

# Eliminar un pago de deuda
@router.delete("/{pago_id}")
def eliminar_pago(pago_id: int, db: Session = Depends(get_db)):
    if pago_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    pago = db.query(PagoModel).filter_by(id=pago_id).first()
    if not pago:
        raise HTTPException(status_code=404, detail="Pago de deuda no encontrado")

    try:
        db.delete(pago)
        db.commit()
        return {"mensaje": "Pago de deuda eliminado correctamente"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar el pago de deuda")
