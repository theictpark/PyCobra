from __future__ import annotations

import sqlite3
from datetime import date, datetime, time
from decimal import Decimal
from pathlib import Path
from typing import Any, TypeVar, Union, get_args, get_origin, get_type_hints
from uuid import UUID

from pycobra.entity.db_set import DbSet
from pycobra.entity.entity import Entity

T = TypeVar("T", bound=Entity)

_SQL_TYPE_MAP: dict[Any, str] = {
    int: "INTEGER",
    str: "TEXT",
    float: "REAL",
    bool: "INTEGER",
    bytes: "BLOB",
    datetime: "TEXT",
    date: "TEXT",
    time: "TEXT",
    Decimal: "REAL",
    UUID: "TEXT",
    dict: "TEXT",
    list: "TEXT",
}


def _resolve_sql_type(py_type: Any) -> str:
    origin = get_origin(py_type)
    if origin is Union or str(origin) == "types.UnionType":
        non_none = [a for a in get_args(py_type) if a is not type(None)]
        if non_none:
            py_type = non_none[0]
            origin = get_origin(py_type)
    if origin in (dict, list):
        return _SQL_TYPE_MAP[origin]
    return _SQL_TYPE_MAP.get(py_type, "TEXT")


class DbContext:
    """Microsoft EF Core-inspired DbContext (CobraEntity) using SQLite/MySQL + py-linq."""

    def __init__(self, connection: str | Path | dict[str, Any] = "database/pycobra.db") -> None:
        if isinstance(connection, dict):
            self.driver = str(connection.get("driver", "sqlite")).lower()
            self._config = connection
        else:
            self.driver = "sqlite"
            self._config = {"driver": "sqlite", "database": str(connection)}

        if self.driver == "mysql":
            import pymysql
            import pymysql.cursors

            self.connection: Any = pymysql.connect(
                host=self._config.get("host", "127.0.0.1"),
                port=int(self._config.get("port", 3306)),
                user=self._config.get("username", "root"),
                password=self._config.get("password", ""),
                database=self._config.get("database", "pycobra"),
                cursorclass=pymysql.cursors.DictCursor,
            )
            self._placeholder = "%s"
            self._pk_sql = "id VARCHAR(36) PRIMARY KEY"
        else:
            db_path = str(self._config.get("database", "database/pycobra.db"))
            if db_path != ":memory:":
                Path(db_path).parent.mkdir(parents=True, exist_ok=True)
            self.connection = sqlite3.connect(db_path, check_same_thread=False)
            self.connection.row_factory = sqlite3.Row
            self._placeholder = "?"
            self._pk_sql = "id TEXT PRIMARY KEY"

        self._added: list[Entity] = []
        self._modified: list[Entity] = []
        self._deleted: list[Entity] = []
        self._entity_types: list[type[Entity]] = []

        self._init_db_sets()

    def _init_db_sets(self) -> None:
        hints = get_type_hints(type(self))
        for attr_name, hint in hints.items():
            if get_origin(hint) is DbSet:
                args = get_args(hint)
                if args:
                    entity_type = args[0]
                    self._entity_types.append(entity_type)
                    setattr(self, attr_name, DbSet(entity_type, self))

    def ensure_created(self) -> None:
        """Create database tables for all registered DbSet entities."""
        cursor = self.connection.cursor()
        for entity_type in self._entity_types:
            table = entity_type.table_name()
            cols_sql: list[str] = [self._pk_sql]
            for col, py_type in entity_type.get_columns().items():
                if col == "id":
                    continue
                sql_type = _resolve_sql_type(py_type)
                raw_attr = getattr(entity_type, col, None)
                unique_sql = " UNIQUE" if getattr(raw_attr, "unique", False) else ""
                cols_sql.append(f"{col} {sql_type}{unique_sql}")
            cursor.execute(f"CREATE TABLE IF NOT EXISTS {table} ({', '.join(cols_sql)})")
        self.connection.commit()

    def _track_added(self, entity: Entity) -> None:
        self._added.append(entity)

    def _track_modified(self, entity: Entity) -> None:
        self._modified.append(entity)

    def _track_deleted(self, entity: Entity) -> None:
        self._deleted.append(entity)

    def _fetch_all(self, entity_type: type[T]) -> list[T]:
        table = entity_type.table_name()
        cursor = self.connection.cursor()
        cursor.execute(f"SELECT * FROM {table}")
        rows = cursor.fetchall()
        return [entity_type(**dict(row)) for row in rows]

    def save_changes(self) -> int:
        """Persist all tracked changes to the database."""
        cursor = self.connection.cursor()
        affected = 0

        for entity in self._added:
            entity.validate()
            table = entity.table_name()
            data = entity.to_dict()
            cols = ", ".join(data.keys())
            placeholders = ", ".join(self._placeholder for _ in data)
            cursor.execute(
                f"INSERT INTO {table} ({cols}) VALUES ({placeholders})",
                tuple(data.values()),
            )
            affected += 1

        for entity in self._modified:
            if entity.id is None:
                continue
            entity.validate()
            table = entity.table_name()
            data = {k: v for k, v in entity.to_dict().items() if k != "id"}
            assignments = ", ".join(f"{k} = {self._placeholder}" for k in data)
            cursor.execute(
                f"UPDATE {table} SET {assignments} WHERE id = {self._placeholder}",
                (*data.values(), entity.id),
            )
            affected += cursor.rowcount

        for entity in self._deleted:
            if entity.id is None:
                continue
            table = entity.table_name()
            cursor.execute(
                f"DELETE FROM {table} WHERE id = {self._placeholder}",
                (entity.id,),
            )
            affected += cursor.rowcount

        self.connection.commit()
        self._added.clear()
        self._modified.clear()
        self._deleted.clear()
        return affected

    def close(self) -> None:
        self.connection.close()


CobraEntity = DbContext
