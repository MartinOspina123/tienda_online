from functools import wraps

from flask import flash, redirect, session, url_for


def login_requerido(funcion):
    @wraps(funcion)
    def decorada(*args, **kwargs):
        if "usuario_id" not in session:
            flash("Debes iniciar sesion para acceder a esa pagina.", "danger")
            return redirect(url_for("login"))
        return funcion(*args, **kwargs)

    return decorada


def rol_requerido(rol):
    def decorador(funcion):
        @wraps(funcion)
        def decorada(*args, **kwargs):
            if "usuario_id" not in session:
                flash("Debes iniciar sesion para acceder a esa pagina.", "danger")
                return redirect(url_for("login"))
            if session.get("usuario_rol") != rol:
                flash("No tienes permisos para acceder a esa pagina.", "danger")
                return redirect(url_for("inicio"))
            return funcion(*args, **kwargs)

        return decorada

    return decorador