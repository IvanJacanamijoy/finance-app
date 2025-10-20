import requests
from datetime import date

BASE_URL = "http://localhost:8001"

def log(msg):
    print(f"[LOG] {msg}")

# ---------- Categoría ----------
categoria = {"nombre": "Salario", "tipo": "ingreso"}
r = requests.post(f"{BASE_URL}/categorias/", json=categoria)
categoria_id = r.json()["id"]
log(f"Categoría creada: {categoria_id}")

# Actualizar categoría
categoria_update = {"nombre": "Salario mensual", "tipo": "ingreso"}
r = requests.put(f"{BASE_URL}/categorias/{categoria_id}", json=categoria_update)
log(f"Categoría actualizada: {r.status_code == 200}")

# ---------- Transacción ----------
transaccion = {
    "nombre": "Pago mensual",
    "valor": 3000.0,
    "tipo": "ingreso",
    "fecha": str(date.today()),
    "categoria_id": categoria_id,
    "fuente_id": None,
    "nota": "Ingreso principal"
}
r = requests.post(f"{BASE_URL}/transacciones/", json=transaccion)
transaccion_id = r.json()["id"]
log(f"Transacción creada: {transaccion_id}")

# Actualizar transacción
transaccion_update = transaccion.copy()
transaccion_update["valor"] = 3200.0
r = requests.put(f"{BASE_URL}/transacciones/{transaccion_id}", json=transaccion_update)
log(f"Transacción actualizada: {r.status_code == 200}")

# ---------- Deuda Programada ----------
deuda = {
    "nombre": "Crédito educativo",
    "valor_total": 12000.0,
    "valor_cuota": 1000.0,
    "fecha_inicio": str(date.today()),
    "periodo": "mensual",
    "duracion": 12,
    "saldo_restante": 12000.0,
    "cuotas_pagadas": 0
}
r = requests.post(f"{BASE_URL}/deudas-programadas/", json=deuda)
deuda_id = r.json()["id"]
log(f"Deuda creada: {deuda_id}")

# Actualizar deuda
deuda_update = deuda.copy()
deuda_update["cuotas_pagadas"] = 1
deuda_update["saldo_restante"] = 11000.0
r = requests.put(f"{BASE_URL}/deudas-programadas/{deuda_id}", json=deuda_update)
log(f"Deuda actualizada: {r.status_code == 200}")

# ---------- Pago Deuda ----------
pago_deuda = {
    "deuda_id": deuda_id,
    "valor_pago": 1000.0,
    "fecha_pago": str(date.today()),
    "tipo_pago": "cuota",
    "transaccion_id": transaccion_id
}
r = requests.post(f"{BASE_URL}/pagos-deuda/", json=pago_deuda)
pago_deuda_id = r.json()["id"]
log(f"Pago de deuda creado: {pago_deuda_id}")

# Actualizar pago deuda
pago_deuda_update = pago_deuda.copy()
pago_deuda_update["valor_pago"] = 1050.0
r = requests.put(f"{BASE_URL}/pagos-deuda/{pago_deuda_id}", json=pago_deuda_update)
log(f"Pago de deuda actualizado: {r.status_code == 200}")

# ---------- Préstamo ----------
prestamo = {
    "nombre": "Préstamo personal",
    "valor_total": 5000.0,
    "valor_cuota": 500.0,
    "fecha_inicio": str(date.today()),
    "periodo": "mensual",
    "duracion": 10,
    "saldo_restante": 5000.0,
    "cuotas_pagadas": 0,
    "entidad": "Banco ABC"
}
r = requests.post(f"{BASE_URL}/prestamos/", json=prestamo)
prestamo_id = r.json()["id"]
log(f"Préstamo creado: {prestamo_id}")

# Actualizar préstamo
prestamo_update = prestamo.copy()
prestamo_update["cuotas_pagadas"] = 1
prestamo_update["saldo_restante"] = 4500.0
r = requests.put(f"{BASE_URL}/prestamos/{prestamo_id}", json=prestamo_update)
log(f"Préstamo actualizado: {r.status_code == 200}")

# ---------- Pago Préstamo ----------
pago_prestamo = {
    "prestamo_id": prestamo_id,
    "valor_pago": 500.0,
    "fecha_pago": str(date.today()),
    "tipo_pago": "cuota",
    "transaccion_id": transaccion_id
}
r = requests.post(f"{BASE_URL}/pagos-prestamo/", json=pago_prestamo)
pago_prestamo_id = r.json()["id"]
log(f"Pago de préstamo creado: {pago_prestamo_id}")

# Actualizar pago préstamo
pago_prestamo_update = pago_prestamo.copy()
pago_prestamo_update["valor_pago"] = 550.0
r = requests.put(f"{BASE_URL}/pagos-prestamo/{pago_prestamo_id}", json=pago_prestamo_update)
log(f"Pago de préstamo actualizado: {r.status_code == 200}")

# ---------- Eliminaciones ----------
r = requests.delete(f"{BASE_URL}/pagos-prestamo/{pago_prestamo_id}")
log(f"Pago de préstamo eliminado: {r.status_code == 200}")

r = requests.delete(f"{BASE_URL}/prestamos/{prestamo_id}")
log(f"Préstamo eliminado: {r.status_code == 200}")

r = requests.delete(f"{BASE_URL}/pagos-deuda/{pago_deuda_id}")
log(f"Pago de deuda eliminado: {r.status_code == 200}")

r = requests.delete(f"{BASE_URL}/deudas-programadas/{deuda_id}")
log(f"Deuda eliminada: {r.status_code == 200}")

r = requests.delete(f"{BASE_URL}/transacciones/{transaccion_id}")
log(f"Transacción eliminada: {r.status_code == 200}")

r = requests.delete(f"{BASE_URL}/categorias/{categoria_id}")
log(f"Categoría eliminada: {r.status_code == 200}")
