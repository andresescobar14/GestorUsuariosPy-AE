"""Conexión a la base de datos MySQL."""

import mysql.connector
from mysql.connector import Error


def create_connection(config):
    """Abre y devuelve una conexión a MySQL.

    Args:
        config (dict): Datos de conexión (host, port, database, user, password).

    Returns:
        Conexión activa a MySQL.

    Raises:
        ConnectionError: Si no se puede conectar al servidor MySQL.
    """
    try:
        return mysql.connector.connect(**config)
    except Error as exc:
        raise ConnectionError(f"No se pudo conectar a MySQL: {exc}") from exc