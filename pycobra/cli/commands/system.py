from __future__ import annotations

import code
import os
import platform
import subprocess
import sys
from pathlib import Path

PYCOBRA_VERSION = "0.1.0"


def cmd_about() -> int:
    print(f"PyCobra Framework v{PYCOBRA_VERSION}")
    print(f"Python: {platform.python_version()} ({sys.executable})")
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Working Dir: {Path.cwd()}")
    return 0


def cmd_new(name: str) -> int:
    target = Path.cwd() / name
    if target.exists():
        print(f"Error: Directory already exists: {target}", file=sys.stderr)
        return 1
    for rel in [
        "app/http/controllers",
        "app/http/middleware",
        "app/models",
        "bootstrap",
        "config",
        "database/migrations",
        "database/seeders",
        "resources/views",
        "routes",
        "tests/feature",
    ]:
        (target / rel).mkdir(parents=True, exist_ok=True)
    (target / "README.md").write_text(f"# {name}\n\nCreated with PyCobra CLI.\n", encoding="utf-8")
    print(f"Created new PyCobra project at: {target}")
    return 0


def cmd_test(filter_name: str | None = None) -> int:
    cmd = [sys.executable, "-m", "unittest"]
    if filter_name:
        cmd.extend(["-k", filter_name])
    else:
        cmd.extend(["discover", "-s", "tests"])
    return subprocess.call(cmd)


def cmd_env_info() -> int:
    print(f"CWD: {Path.cwd()}")
    print(f"Python: {sys.executable}")
    print(f".env exists: {(Path.cwd() / '.env').exists()}")
    print(f"VIRTUAL_ENV: {os.environ.get('VIRTUAL_ENV', 'not set')}")
    return 0


def cmd_env_create() -> int:
    env_path = Path.cwd() / ".env"
    if env_path.exists():
        print(f".env already exists: {env_path}")
        return 0
    env_path.write_text("APP_NAME=PyCobra\nAPP_ENV=local\nAPP_DEBUG=true\nDB_CONNECTION=sqlite\n", encoding="utf-8")
    print(f"Created: {env_path}")
    return 0


def cmd_tinker() -> int:
    banner = f"PyCobra Tinker (Python {platform.python_version()}) — type exit() or Ctrl+Z to quit."
    code.interact(banner=banner, local={"Path": Path})
    return 0


def cmd_migrate() -> int:
    cwd = str(Path.cwd())
    if cwd not in sys.path:
        sys.path.insert(0, cwd)

    try:
        from bootstrap.app import db
    except Exception as exc:
        if getattr(exc, "args", None) and exc.args[0] == 1049:
            from config.database import get_connection_config
            import pymysql

            cfg = get_connection_config()
            db_name = str(cfg.get("database", ""))
            ans = input(f"Database '{db_name}' is not existing. Do you want to create it? (yes/no) [yes]: ").strip().lower()
            if ans == "":
                ans = "yes"
            if ans not in ("yes", "y"):
                print("[cobra] Migration cancelled.")
                return 1

            conn = pymysql.connect(
                host=cfg.get("host", "127.0.0.1"),
                port=int(cfg.get("port", 3306)),
                user=cfg.get("user", "root"),
                password=cfg.get("password", ""),
            )
            try:
                with conn.cursor() as cur:
                    cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
                conn.commit()
                print(f"[cobra] Created database '{db_name}'.")
            finally:
                conn.close()

            from app.models import AppDbContext
            db = AppDbContext(cfg)
        else:
            raise

    if db is None:
        print("Error: AppDbContext is not configured.", file=sys.stderr)
        return 1

    from pycobra.entity.db_set import DbSet
    sets = {k: v for k, v in vars(db).items() if isinstance(v, DbSet)}
    migration_names = [f"create_{ds.entity_type.table_name()}_table" for ds in sets.values()]

    is_mysql = getattr(db, "driver", "sqlite") == "mysql"
    cur = db.connection.cursor()
    if is_mysql:
        cur.execute(
            "CREATE TABLE IF NOT EXISTS migrations ("
            "id INT AUTO_INCREMENT PRIMARY KEY, "
            "migration VARCHAR(255) NOT NULL UNIQUE, "
            "batch INT NOT NULL, "
            "migrated_at VARCHAR(64) NOT NULL)"
        )
    else:
        cur.execute(
            "CREATE TABLE IF NOT EXISTS migrations ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "migration TEXT NOT NULL UNIQUE, "
            "batch INTEGER NOT NULL, "
            "migrated_at TEXT NOT NULL)"
        )
    db.connection.commit()
    cur.execute("SELECT migration, batch FROM migrations")
    rows = cur.fetchall()
    cur.close()

    recorded = {str(r["migration"] if isinstance(r, dict) else r[0]) for r in rows}
    max_batch = max((int(r["batch"] if isinstance(r, dict) else r[1]) for r in rows), default=0)

    pending = [m for m in migration_names if m not in recorded]
    if not pending:
        print("[cobra] Nothing to migrate.")
        return 0

    db.ensure_created()

    from datetime import datetime, timezone
    now = datetime.now(timezone.utc).isoformat()
    next_batch = max_batch + 1
    placeholder = "%s" if is_mysql else "?"
    cur = db.connection.cursor()
    for mig in pending:
        cur.execute(
            f"INSERT INTO migrations (migration, batch, migrated_at) VALUES ({placeholder}, {placeholder}, {placeholder})",
            (mig, next_batch, now),
        )
    cur.close()
    db.connection.commit()

    print(f"[cobra] Migrated: {', '.join(pending)} (batch {next_batch}).")
    return 0


def cmd_migrate_fresh(model_name: str | None = None) -> int:
    cwd = str(Path.cwd())
    if cwd not in sys.path:
        sys.path.insert(0, cwd)
    from bootstrap.app import db

    if db is None:
        print("Error: AppDbContext is not configured.", file=sys.stderr)
        return 1

    from pycobra.entity.db_set import DbSet
    sets = {k: v for k, v in vars(db).items() if isinstance(v, DbSet)}
    cur = db.connection.cursor()
    if model_name:
        target = model_name.strip().lower()
        matched = [
            ds for attr, ds in sets.items()
            if ds.entity_type.__name__.lower() == target or attr.lower() == target
        ]
        if not matched:
            print(f"Error: Model '{model_name}' not found in AppDbContext.", file=sys.stderr)
            return 1
        for ds in matched:
            table = ds.entity_type.table_name()
            cur.execute(f"DROP TABLE IF EXISTS {table}")
            print(f"[cobra] Dropped table: {table}")
        db.connection.commit()
        cur.close()
        db.ensure_created()
        print(f"[cobra] Recreated table for model '{model_name}'.")
        return 0

    for ds in sets.values():
        table = ds.entity_type.table_name()
        cur.execute(f"DROP TABLE IF EXISTS {table}")
    cur.execute("DROP TABLE IF EXISTS migrations")
    db.connection.commit()
    cur.close()
    db.ensure_created()
    print("[cobra] All database tables dropped and recreated.")
    return 0


def cmd_stub(command: str, extra: str | None = None) -> int:
    detail = f" ({extra})" if extra else ""
    print(f"[cobra] Executed '{command}'{detail}.")
    return 0
