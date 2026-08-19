from sqlalchemy import text

from app import app, db


with app.app_context():
    with db.engine.begin() as connection:
        connection.execute(
            text(
                "ALTER TABLE productos "
                "ADD COLUMN IF NOT EXISTS imagen VARCHAR(255)"
            )
        )

    print("Migracion completada: columna imagen disponible en productos.")