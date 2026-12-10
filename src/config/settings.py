"""Carga y validación de variables de entorno para la conexión a MySQL."""

import os

from dotenv import load_dotenv

# Lista de variables obligatorias que deben existir en el archivo .env
REQUIRED_ENV_VARS = (
    "DB_HOST",
    "DB_PORT",
    "DB_NAME",
    "DB_USER",
    "DB_PASSWORD",
)


def load_db_config() -> dict[str, str | int]:
    """Carga y valida los datos de conexión a MySQL desde el archivo .env.

    Returns:
        dict[str, str | int]: Diccionario con las claves ``host``, ``port``,
            ``database``, ``user`` y ``password`` listas para el conector MySQL.

    Raises:
        ValueError: Si falta alguna variable de entorno requerida o si
            ``DB_PORT`` no es un número entero válido.
    """
    load_dotenv()

    # Recolectamos todas las variables faltantes para informarlas de una vez
    missing_vars = []
    for var_name in REQUIRED_ENV_VARS:
        value = os.getenv(var_name)

        # DB_PASSWORD puede estar vacía (por ejemplo, root sin clave en XAMPP),
        # pero la variable igual debe estar declarada en el .env.
        if value is None or (var_name != "DB_PASSWORD" and value.strip() == ""):
            missing_vars.append(var_name)

    if missing_vars:
        missing_str = ", ".join(missing_vars)
        raise ValueError(
            f"Faltan variables de entorno requeridas en .env: {missing_str}"
        )

    # Las variables de entorno siempre se leen como texto; el puerto debe ser int
    raw_port = os.getenv("DB_PORT", "").strip()
    try:
        port = int(raw_port)
    except ValueError as exc:
        raise ValueError(
            f"La variable DB_PORT debe ser un número entero válido (valor recibido: '{raw_port}')."
        ) from exc

    return {
        "host": os.getenv("DB_HOST", "").strip(),
        "port": port,
        "database": os.getenv("DB_NAME", "").strip(),
        "user": os.getenv("DB_USER", "").strip(),
        "password": os.getenv("DB_PASSWORD", ""),
    }