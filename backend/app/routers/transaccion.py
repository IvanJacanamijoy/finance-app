from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.models.transaccion import Transaccion as TransaccionModel
from app.schemas.transaccion import TransaccionCreate, Transaccion

router = APIRouter(prefix="/transacciones",tags=["Transacciones"])

# Obtener todas las transacciones
@router.get("/", response_model=list[Transaccion])
def listar_transacciones(db: Session = Depends(get_db)):
    try:
        return db.query(TransaccionModel).all()
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al consultar transacciones")

# Obtener una transacción por ID
@router.get("/{transaccion_id}", response_model=Transaccion)
def obtener_transaccion(transaccion_id: int, db: Session = Depends(get_db)):
    if transaccion_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    transaccion = db.query(TransaccionModel).filter_by(id=transaccion_id).first()
    if not transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")
    return transaccion

# Crear una nueva transacción
@router.post("/", response_model=Transaccion)
def crear_transaccion(datos: TransaccionCreate, db: Session = Depends(get_db)):
    try:
        nueva = TransaccionModel(**datos.dict())
        db.add(nueva)
        db.commit()
        db.refresh(nueva)
        return nueva
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al crear la transacción")

# Actualizar una transacción existente
@router.put("/{transaccion_id}", response_model=Transaccion)
def actualizar_transaccion(transaccion_id: int, datos: TransaccionCreate, db: Session = Depends(get_db)):
    if transaccion_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    transaccion = db.query(TransaccionModel).filter_by(id=transaccion_id).first()
    if not transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")

    try:
        for campo, valor in datos.dict().items():
            setattr(transaccion, campo, valor)
        db.commit()
        db.refresh(transaccion)
        return transaccion
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar la transacción")

# Eliminar una transacción
@router.delete("/{transaccion_id}")
def eliminar_transaccion(transaccion_id: int, db: Session = Depends(get_db)):
    if transaccion_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    transaccion = db.query(TransaccionModel).filter_by(id=transaccion_id).first()
    if not transaccion:
        raise HTTPException(status_code=404, detail="Transacción no encontrada")

    try:
        db.delete(transaccion)
        db.commit()
        return {"mensaje": "Transacción eliminada correctamente"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar la transacción")
