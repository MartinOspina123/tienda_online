# Tienda Online

Aplicacion web de una tienda online desarrollada con Flask y PostgreSQL. El proyecto incluye catalogo de productos con herencia polimorfica, autenticacion, roles, CRUD administrativo, carrito de compras y subida de imagenes.

## Funcionalidades

- Productos fisicos, digitales y perecibles.
- Calculo de precio final segun el tipo de producto.
- Registro, login, logout y contrasenas protegidas mediante hash.
- Roles de administrador y cliente.
- CRUD de productos para administradores.
- Carrito de compras por sesion.
- Subida de imagenes JPG, JPEG, PNG, GIF y WEBP.
- Imagen predeterminada para productos sin imagen.
- Interfaz responsive con Bootstrap y estilos propios.

## Requisitos

- Python 3.10 o superior.
- PostgreSQL.
- Base de datos llamada `tienda_online`.

## Instalacion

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

4. Crea un archivo `.env` en la raiz del proyecto. No lo subas a GitHub:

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

   La migracion agrega la columna `imagen` sin borrar los datos existentes.

6. Si necesitas crear la base de datos y los datos de demostracion desde cero, ejecuta:

   ```powershell
   python init_db.py
   ```

   **Advertencia:** este script borra y recrea las tablas. No lo ejecutes en una base de datos con datos que quieras conservar.

## Ejecucion

```powershell
python app.py
```

Abre [http://127.0.0.1:5000](http://127.0.0.1:5000).

## Credenciales de prueba

| Rol | Correo | Contrasena |
|---|---|---|
| Administrador | `admin@tienda.com` | `admin123` |
| Cliente | `cliente@tienda.com` | `cliente123` |

Las contrasenas se guardan como hashes en PostgreSQL, no como texto plano.

## Uso de roles

- El administrador puede crear, editar, desactivar productos y subir imagenes.
- El cliente puede ver el catalogo y utilizar el carrito.
- Los visitantes no pueden acceder a las rutas protegidas.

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