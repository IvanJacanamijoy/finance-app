from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from app.database import get_db
from app.models.categoria import Categoria as CategoriaModel
from app.schemas.categoria import CategoriaCreate, Categoria

router = APIRouter(
    prefix="/categorias",
    tags=["Categorías"]
)

# Obtener todas las categorías
@router.get("/", response_model=list[Categoria])
def listar_categorias(db: Session = Depends(get_db)):
    try:
        return db.query(CategoriaModel).all()
    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al consultar categorías")

# Obtener una categoría por ID
@router.get("/{categoria_id}", response_model=Categoria)
def obtener_categoria(categoria_id: int, db: Session = Depends(get_db)):
    if categoria_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    categoria = db.query(CategoriaModel).filter_by(id=categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return categoria

# Crear una nueva categoría
@router.post("/", response_model=Categoria)
def crear_categoria(datos: CategoriaCreate, db: Session = Depends(get_db)):
    try:
        nueva = CategoriaModel(**datos.dict())
        db.add(nueva)
        db.commit()
        db.refresh(nueva)
        return nueva
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al crear la categoría")

# Actualizar una categoría existente
@router.put("/{categoria_id}", response_model=Categoria)
def actualizar_categoria(categoria_id: int, datos: CategoriaCreate, db: Session = Depends(get_db)):
    if categoria_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    categoria = db.query(CategoriaModel).filter_by(id=categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    try:
        for campo, valor in datos.dict().items():
            setattr(categoria, campo, valor)
        db.commit()
        db.refresh(categoria)
        return categoria
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar la categoría")

# Eliminar una categoría
@router.delete("/{categoria_id}")
def eliminar_categoria(categoria_id: int, db: Session = Depends(get_db)):
    if categoria_id <= 0:
        raise HTTPException(status_code=400, detail="ID inválido")

    categoria = db.query(CategoriaModel).filter_by(id=categoria_id).first()
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")

    try:
        db.delete(categoria)
        db.commit()
        return {"mensaje": "Categoría eliminada correctamente"}
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar la categoría")
