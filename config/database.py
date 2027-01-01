from __future__ import annotations

import os
from typing import Any

DATABASE: dict[str, Any] = {
    "default": os.getenv("DB_CONNECTION", "sqlite"),
    "connections": {
        "sqlite": {
            "driver": "sqlite",
            "database": os.getenv("DB_DATABASE", "database/pycobra.db"),
        },
        "mysql": {
            "driver": "mysql",
            "host": os.getenv("DB_HOST", "127.0.0.1"),
            "port": int(os.getenv("DB_PORT", "3306")),
            "database": os.getenv("DB_DATABASE", "pycobra"),
            "username": os.getenv("DB_USERNAME", "root"),
            "password": os.getenv("DB_PASSWORD", "root"),
        },
    },
}


def get_connection_config() -> dict[str, Any]:
    default_conn = DATABASE["default"]
    return DATABASE["connections"][default_conn]


def get_database_path() -> str:
    return str(get_connection_config()["database"])
