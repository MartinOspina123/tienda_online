# Tienda Online

Aplicacion web de una tienda online desarrollada con Flask y PostgreSQL.

## Instalacion y ejecucion

1. Clona el repositorio y entra en la carpeta:

   ```powershell
   git clone https://github.com/MartinOspina123/tienda_online.git
   cd tienda_online
   ```

2. Crea y activa el entorno virtual:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. Instala las dependencias:

   ```powershell
   pip install -r requirements.txt
   ```

4. Crea un archivo `.env` en la raiz del proyecto:

   ```text
   DB_USER=postgres
   DB_PASSWORD=tu_contrasena_de_postgresql
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=tienda_online
   SECRET_KEY=una-clave-secreta-larga
   ```

5. Ejecuta la migracion de imagenes:

   ```powershell
   python migrate_db.py
   ```

6. Inicia la aplicacion:

```powershell
python app.py
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Credenciales de prueba

| Rol | Correo | Contrasena |
|---|---|---|
| Administrador | `admin@tienda.com` | `admin123` |
| Cliente | `cliente@tienda.com` | `cliente123` |

## Capturas de pantalla

### Catalogo

![Catalogo](docs/capturas/catalogo.png)

### Detalle de producto

![Detalle de producto](docs/capturas/detalle.png)

### Carrito

![Carrito](docs/capturas/carrito.png)

## Estructura principal

```text
tienda_online/
├── app.py
├── auth.py
├── config.py
├── init_db.py
├── migrate_db.py
├── models.py
├── requirements.txt
├── static/
│   ├── css/style.css
│   ├── img/producto-default.svg
│   └── uploads/
└── templates/
```