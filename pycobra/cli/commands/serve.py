from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path
from wsgiref.simple_server import make_server

WATCH_EXTENSIONS = {".py", ".html", ".css", ".js"}
IGNORE_DIRS = {"__pycache__", ".git", ".venv", "venv", "node_modules"}


def serve(host: str = "127.0.0.1", port: int = 8000) -> None:
    """Start the PyCobra WSGI development server."""
    cwd = str(Path.cwd())
    if cwd not in sys.path:
        sys.path.insert(0, cwd)
    from bootstrap.app import kernel

    with make_server(host, port, kernel) as httpd:
        print(f"PyCobra server running at http://{host}:{port}")
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


def _snapshot_mtimes(root: Path) -> dict[Path, float]:
    mtimes: dict[Path, float] = {}
    for path in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in WATCH_EXTENSIONS:
            try:
                mtimes[path] = path.stat().st_mtime
            except OSError:
                pass
    return mtimes


def dev(host: str = "127.0.0.1", port: int = 8000, interval: float = 0.8) -> None:
    """Start the server with auto-reload on file save."""
    root = Path.cwd()
    cmd = [sys.executable, "-m", "pycobra.cli.main", "serve", "--host", host, "--port", str(port)]
    print(f"PyCobra dev mode watching {root} ...")

    process = subprocess.Popen(cmd)
    last_snapshot = _snapshot_mtimes(root)

    try:
        while True:
            time.sleep(interval)
            current_snapshot = _snapshot_mtimes(root)
            if current_snapshot != last_snapshot:
                print("\n[cobra dev] File change detected. Reloading server...")
                process.terminate()
                process.wait(timeout=5)
                process = subprocess.Popen(cmd)
                last_snapshot = current_snapshot
    except KeyboardInterrupt:
        print("\n[cobra dev] Stopping...")
        process.terminate()
        process.wait(timeout=5)
