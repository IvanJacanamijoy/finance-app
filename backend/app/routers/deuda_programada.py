from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.models.deuda_programada import DeudaProgramada as DeudaModel
from app.schemas.deuda_programada import DeudaProgramadaCreate, DeudaProgramada

router = APIRouter(
    prefix="/deudas-programadas",
    tags=["Deudas Programadas"]
)

# Obtener todas las deudas programadas
@router.get("/", response_model=list[DeudaProgramada])
def listar_deudas(db: Session = Depends(get_db)):
    try:
        return db.query(DeudaModel).all()
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al consultar deudas programadas")

# Obtener una deuda por ID
@router.get("/{deuda_id}", response_model=DeudaProgramada)
def obtener_deuda(deuda_id: int, db: Session = Depends(get_db)):
    if deuda_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    deuda = db.query(DeudaModel).filter_by(id=deuda_id).first()
    if not deuda:
        raise HTTPException(status_code=404, detail="Deuda programada no encontrada")
    return deuda

# Crear una nueva deuda programada
@router.post("/", response_model=DeudaProgramada)
def crear_deuda(datos: DeudaProgramadaCreate, db: Session = Depends(get_db)):
    try:
        nueva = DeudaModel(**datos.dict())
        db.add(nueva)
        db.commit()
        db.refresh(nueva)
        return nueva
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al crear la deuda programada")

# Actualizar una deuda existente
@router.put("/{deuda_id}", response_model=DeudaProgramada)
def actualizar_deuda(deuda_id: int, datos: DeudaProgramadaCreate, db: Session = Depends(get_db)):
    if deuda_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    deuda = db.query(DeudaModel).filter_by(id=deuda_id).first()
    if not deuda:
        raise HTTPException(status_code=404, detail="Deuda programada no encontrada")

    try:
        for campo, valor in datos.dict().items():
            setattr(deuda, campo, valor)
        db.commit()
        db.refresh(deuda)
        return deuda
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar la deuda programada")

# Eliminar una deuda programada
@router.delete("/{deuda_id}")
def eliminar_deuda(deuda_id: int, db: Session = Depends(get_db)):
    if deuda_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    deuda = db.query(DeudaModel).filter_by(id=deuda_id).first()
    if not deuda:
        raise HTTPException(status_code=404, detail="Deuda programada no encontrada")

    try:
        db.delete(deuda)
        db.commit()
        return {"mensaje": "Deuda programada eliminada correctamente"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar la deuda programada")
