from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_db, crear_tablas

app = FastAPI(title="API Billetera Virtual Fintech")

crear_tablas()

class NuevaCuenta(BaseModel):
    titular: str
    alias: str
    saldo_inicial: float = 0.0

class Transferencia(BaseModel):
    origen_alias: str
    destino_alias: str
    monto: float

@app.post("/cuentas/", status_code=201)
def crear_cuenta(cuenta: NuevaCuenta):
    if cuenta.saldo_inicial < 0:
        raise HTTPException(status_code=400, detail="El saldo inicial no puede ser negativo")
    
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO cuentas (titular, alias, saldo) VALUES (?, ?, ?)",
            (cuenta.titular, cuenta.alias.lower(), cuenta.saldo_inicial)
        )
        conn.commit()
        return {"mensaje": "Cuenta creada exitosamente", "alias": cuenta.alias.lower()}
    except Exception:
        raise HTTPException(status_code=400, detail="El alias ya está en uso")
    finally:
        conn.close()

@app.get("/cuentas/{alias}")
def consultar_cuenta(alias: str):
    conn = get_db()
    cuenta = conn.execute("SELECT * FROM cuentas WHERE alias = ?", (alias.lower(),)).fetchone()
    conn.close()
    
    if not cuenta:
        raise HTTPException(status_code=404, detail="Cuenta no encontrada")
    return dict(cuenta)

@app.post("/transferir/")
def transferir(datos: Transferencia):
    if datos.monto <= 0:
        raise HTTPException(status_code=400, detail="El monto debe ser mayor a cero")
    if datos.origen_alias.lower() == datos.destino_alias.lower():
        raise HTTPException(status_code=400, detail="No podés transferirte a la misma cuenta")

    conn = get_db()
    try:
        origen = conn.execute("SELECT * FROM cuentas WHERE alias = ?", (datos.origen_alias.lower(),)).fetchone()
        destino = conn.execute("SELECT * FROM cuentas WHERE alias = ?", (datos.destino_alias.lower(),)).fetchone()

        if not origen or not destino:
            raise HTTPException(status_code=404, detail="Cuenta de origen o destino inexistente")
        
        if origen["saldo"] < datos.monto:
            raise HTTPException(status_code=400, detail="Fondos insuficientes")

        conn.execute("UPDATE cuentas SET saldo = saldo - ? WHERE alias = ?", (datos.monto, origen["alias"]))
        conn.execute("UPDATE cuentas SET saldo = saldo + ? WHERE alias = ?", (datos.monto, destino["alias"]))
        conn.execute(
            "INSERT INTO movimientos (origen_alias, destino_alias, monto) VALUES (?, ?, ?)",
            (origen["alias"], destino["alias"], datos.monto)
        )
        conn.commit()
        return {"mensaje": "Transferencia exitosa", "monto": datos.monto}
    finally:
        conn.close()

@app.get("/movimientos/{alias}")
def ver_movimientos(alias: str):
    conn = get_db()
    movs = conn.execute(
        "SELECT * FROM movimientos WHERE origen_alias = ? OR destino_alias = ? ORDER BY fecha DESC",
        (alias.lower(), alias.lower())
    ).fetchall()
    conn.close()
    return [dict(m) for m in movs]
