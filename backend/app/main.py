from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db


from app.routers import (
    transaccion,
    categoria,
    deuda_programada,
    pagoDeuda,
    prestamo,
    pagoPrestamo
)

app = FastAPI(
    title="API de Finanzas Personales",
    description="Backend modular para gestionar transacciones, deudas y préstamos",
    version="1.0.0"
)

# Configuración de CORS (útil para conectar con el frontend Tango)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Puedes restringir esto a ["http://localhost:3000"] si usas Tango local
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montaje de routers
app.include_router(transaccion.router)
app.include_router(categoria.router)
app.include_router(deuda_programada.router)
app.include_router(pagoDeuda.router)
app.include_router(prestamo.router)
app.include_router(pagoPrestamo.router)

# Ruta raíz opcional
@app.get("/")
def root():
    return {"mensaje": "API de Finanzas Personales activa"}


@app.on_event("startup")
def startup():
    init_db()