from pathlib import Path
from uuid import uuid4

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename

from auth import login_requerido, rol_requerido
from config import Config
from models import (
    Producto,
    ProductoDigital,
    ProductoFisico,
    ProductoPerecible,
    Usuario,
    db,
)


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

UPLOAD_FOLDER = Path(app.root_path) / "static" / "uploads"
ALLOWED_IMAGE_EXTENSIONS = {"gif", "jpg", "jpeg", "png", "webp"}
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)


def guardar_imagen(archivo):
    if not archivo or not archivo.filename:
        return None

    nombre_seguro = secure_filename(archivo.filename)
    if "." not in nombre_seguro:
        raise ValueError("La imagen debe tener una extension valida.")

    extension = nombre_seguro.rsplit(".", 1)[1].lower()
    if extension not in ALLOWED_IMAGE_EXTENSIONS:
        raise ValueError("Formato de imagen no permitido.")

    nombre_unico = f"{uuid4().hex}_{nombre_seguro}"
    archivo.save(UPLOAD_FOLDER / nombre_unico)
    return nombre_unico


@app.route("/")
def inicio():
    productos = Producto.query.filter_by(activo=True).all()
    return render_template("index.html", productos=productos)


@app.route("/producto/<int:producto_id>")
def detalle_producto(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    return render_template("detalle.html", producto=producto)


@app.route("/productos/nuevo/fisico", methods=["GET", "POST"])
@rol_requerido("admin")
def nuevo_producto_fisico():
    if request.method == "POST":
        try:
            producto = ProductoFisico(
                codigo=request.form["codigo"],
                nombre=request.form["nombre"],
                precio_base=float(request.form["precio_base"]),
                stock=int(request.form["stock"]),
                peso_kg=float(request.form["peso_kg"]),
                costo_envio_por_kg=float(request.form["costo_envio_por_kg"]),
                imagen=guardar_imagen(request.files.get("imagen")),
            )
            db.session.add(producto)
            db.session.commit()
            flash(
                f"Producto fisico '{producto.nombre}' creado correctamente.",
                "success",
            )
            return redirect(url_for("inicio"))
        except ValueError:
            flash("Revisa los campos numericos y el formato de la imagen.", "danger")
        except Exception:
            db.session.rollback()
            flash(
                "Ocurrio un error. Verifica que el codigo no este repetido.",
                "danger",
            )

    return render_template("nuevo_fisico.html")


@app.route("/productos/nuevo/digital", methods=["GET", "POST"])
@rol_requerido("admin")
def nuevo_producto_digital():
    if request.method == "POST":
        try:
            producto = ProductoDigital(
                codigo=request.form["codigo"],
                nombre=request.form["nombre"],
                precio_base=float(request.form["precio_base"]),
                stock=int(request.form["stock"]),
                licencia=request.form["licencia"],
                imagen=guardar_imagen(request.files.get("imagen")),
            )
            db.session.add(producto)
            db.session.commit()
            flash(
                f"Producto digital '{producto.nombre}' creado correctamente.",
                "success",
            )
            return redirect(url_for("inicio"))
        except ValueError:
            flash("Revisa los campos numericos y el formato de la imagen.", "danger")
        except Exception:
            db.session.rollback()
            flash(
                "Ocurrio un error. Verifica que el codigo no este repetido.",
                "danger",
            )

    return render_template("nuevo_digital.html")


@app.route("/productos/nuevo/perecible", methods=["GET", "POST"])
@rol_requerido("admin")
def nuevo_producto_perecible():
    if request.method == "POST":
        try:
            producto = ProductoPerecible(
                codigo=request.form["codigo"],
                nombre=request.form["nombre"],
                precio_base=float(request.form["precio_base"]),
                stock=int(request.form["stock"]),
                dias_para_vencer=int(request.form["dias_para_vencer"]),
                imagen=guardar_imagen(request.files.get("imagen")),
            )
            db.session.add(producto)
            db.session.commit()
            flash(
                f"Producto perecible '{producto.nombre}' creado correctamente.",
                "success",
            )
            return redirect(url_for("inicio"))
        except ValueError:
            flash("Revisa los campos numericos y el formato de la imagen.", "danger")
        except Exception:
            db.session.rollback()
            flash(
                "Ocurrio un error. Verifica que el codigo no este repetido.",
                "danger",
            )

    return render_template("nuevo_perecible.html")


@app.route("/productos/<int:producto_id>/editar", methods=["GET", "POST"])
@rol_requerido("admin")
def editar_producto(producto_id):
    producto = Producto.query.get_or_404(producto_id)

    if request.method == "POST":
        try:
            producto.nombre = request.form["nombre"]
            producto.precio_base = float(request.form["precio_base"])
            producto.stock = int(request.form["stock"])
            imagen = guardar_imagen(request.files.get("imagen"))
            if imagen:
                producto.imagen = imagen
            db.session.commit()
            flash(
                f"Producto '{producto.nombre}' actualizado correctamente.",
                "success",
            )
            return redirect(url_for("detalle_producto", producto_id=producto.id))
        except ValueError:
            flash("Revisa los campos numericos y el formato de la imagen.", "danger")
        except Exception:
            db.session.rollback()
            flash("No se pudieron guardar los cambios.", "danger")

    return render_template("editar.html", producto=producto)


@app.route("/productos/<int:producto_id>/eliminar", methods=["POST"])
@rol_requerido("admin")
def eliminar_producto(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    producto.activo = False
    db.session.commit()
    flash(f"Producto '{producto.nombre}' desactivado del catalogo.", "success")
    return redirect(url_for("inicio"))


@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        email = request.form["email"].strip().lower()

        if Usuario.query.filter_by(email=email).first():
            flash("Ya existe una cuenta con ese correo.", "danger")
            return render_template("registro.html")

        usuario = Usuario(
            nombre=request.form["nombre"],
            email=email,
            rol="cliente",
        )
        usuario.set_password(request.form["password"])
        db.session.add(usuario)
        db.session.commit()

        flash("Cuenta creada correctamente. Ya puedes iniciar sesion.", "success")
        return redirect(url_for("login"))

    return render_template("registro.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and usuario.check_password(password):
            session["usuario_id"] = usuario.id
            session["usuario_nombre"] = usuario.nombre
            session["usuario_rol"] = usuario.rol
            flash(f"Bienvenido, {usuario.nombre}!", "success")
            return redirect(url_for("inicio"))

        flash("Correo o contrasena incorrectos.", "danger")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Sesion cerrada correctamente.", "success")
    return redirect(url_for("inicio"))


@app.route("/carrito/agregar/<int:producto_id>", methods=["POST"])
@login_requerido
def agregar_carrito(producto_id):
    producto = Producto.query.get_or_404(producto_id)

    carrito = session.get("carrito", {})
    clave = str(producto_id)
    carrito[clave] = carrito.get(clave, 0) + 1
    session["carrito"] = carrito

    flash(f"'{producto.nombre}' agregado al carrito.", "success")
    return redirect(request.referrer or url_for("inicio"))


@app.route("/carrito")
@login_requerido
def ver_carrito():
    carrito = session.get("carrito", {})
    items = []
    total = 0.0

    for clave, cantidad in carrito.items():
        producto = db.session.get(Producto, int(clave))
        if producto:
            subtotal = producto.precio_final() * cantidad
            total += subtotal
            items.append(
                {
                    "producto": producto,
                    "cantidad": cantidad,
                    "subtotal": subtotal,
                }
            )

    return render_template("carrito.html", items=items, total=total)


@app.route("/carrito/eliminar/<int:producto_id>", methods=["POST"])
@login_requerido
def eliminar_carrito(producto_id):
    carrito = session.get("carrito", {})
    clave = str(producto_id)

    if clave in carrito:
        del carrito[clave]
        session["carrito"] = carrito
        flash("Producto quitado del carrito.", "success")

    return redirect(url_for("ver_carrito"))


if __name__ == "__main__":
    app.run(debug=True)
