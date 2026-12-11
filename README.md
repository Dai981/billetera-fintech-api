# API de Billetera Virtual (Fintech)

API REST desarrollada en **Python** utilizando **FastAPI** y **SQLite** que simula las operaciones principales de una billetera virtual: creación de cuentas mediante alias, consulta de saldos, transferencias entre usuarios con validaciones de negocio e historial de movimientos.

Este proyecto fue desarrollado como práctica de ingeniería de software **Back-End**, aplicando reglas de negocio del sector financiero, persistencia en bases de datos relacionales y validación estricta de datos.

---

## Funcionalidades principales

* **Gestión de cuentas:** Alta de cuentas asociadas a un identificador único (`alias`) con saldo inicial configurable y consulta de estado por usuario.
* **Procesamiento de transferencias:** Ejecución de movimientos entre cuentas incorporando validaciones de seguridad e integridad:
  * Verificación de existencia de las cuentas de origen y destino.
  * Validación de montos mayores a cero y bloqueo de transferencias hacia la misma cuenta.
  * Control de **fondos suficientes** previo a la operación para evitar saldos negativos.
* **Auditoría e historial de movimientos:** Registro automático con marca de tiempo (`TIMESTAMP`) de cada transacción efectuada, consultable por alias.
* **Documentación interactiva:** Interfaz generada automáticamente mediante OpenAPI / Swagger UI para la ejecución y prueba de endpoints.

---

## Stack tecnológico

* **Lenguaje:** Python 3
* **Framework Web:** FastAPI
* **Servidor ASGI:** Uvicorn
* **Base de datos:** SQLite (`sqlite3`)
* **Validación de esquemas:** Pydantic

---

## Instalación y ejecución local

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Dai981/billetera-fintech-api.git
   cd billetera-fintech-api
   ```

2. **Crear y activar un entorno virtual:**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En macOS/Linux:
   source venv/bin/activate
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Iniciar el servidor de desarrollo:**
   ```bash
   python -m uvicorn main:app --reload
   ```

5. **Acceder a la documentación interactiva:**
   Ingresar desde el navegador a `http://127.0.0.1:8000/docs` para probar los endpoints disponibles.

---

## Especificación de endpoints

| Método | Ruta | Descripción |
| :--- | :--- | :--- |
| `POST` | `/cuentas/` | Crea una nueva cuenta de usuario con titular, alias y saldo inicial. |
| `GET` | `/cuentas/{alias}` | Consulta el titular y el saldo disponible de una cuenta específica. |
| `POST` | `/transferir/` | Ejecuta una transferencia entre dos alias validando saldo y existencia de cuentas. |
| `GET` | `/movimientos/{alias}` | Devuelve el historial cronológico de transferencias enviadas y recibidas por una cuenta. |
