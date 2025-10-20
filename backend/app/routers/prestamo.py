from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.models.prestamo import Prestamo as PrestamoModel
from app.schemas.prestamo import PrestamoCreate, Prestamo

router = APIRouter(
    prefix="/prestamos",
    tags=["Préstamos"]
)

# Obtener todos los préstamos
@router.get("/", response_model=list[Prestamo])
def listar_prestamos(db: Session = Depends(get_db)):
    try:
        return db.query(PrestamoModel).all()
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al consultar préstamos")

# Obtener un préstamo por ID
@router.get("/{prestamo_id}", response_model=Prestamo)
def obtener_prestamo(prestamo_id: int, db: Session = Depends(get_db)):
    if prestamo_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    prestamo = db.query(PrestamoModel).filter_by(id=prestamo_id).first()
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")
    return prestamo

# Crear un nuevo préstamo
@router.post("/", response_model=Prestamo)
def crear_prestamo(datos: PrestamoCreate, db: Session = Depends(get_db)):
    try:
        nuevo = PrestamoModel(**datos.dict())
        db.add(nuevo)
        db.commit()
        db.refresh(nuevo)
        return nuevo
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al registrar el préstamo")

# Actualizar un préstamo existente
@router.put("/{prestamo_id}", response_model=Prestamo)
def actualizar_prestamo(prestamo_id: int, datos: PrestamoCreate, db: Session = Depends(get_db)):
    if prestamo_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    prestamo = db.query(PrestamoModel).filter_by(id=prestamo_id).first()
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")

    try:
        for campo, valor in datos.dict().items():
            setattr(prestamo, campo, valor)
        db.commit()
        db.refresh(prestamo)
        return prestamo
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar el préstamo")

# Eliminar un préstamo
@router.delete("/{prestamo_id}")
def eliminar_prestamo(prestamo_id: int, db: Session = Depends(get_db)):
    if prestamo_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    prestamo = db.query(PrestamoModel).filter_by(id=prestamo_id).first()
    if not prestamo:
        raise HTTPException(status_code=404, detail="Préstamo no encontrado")

    try:
        db.delete(prestamo)
        db.commit()
        return {"mensaje": "Préstamo eliminado correctamente"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar el préstamo")
