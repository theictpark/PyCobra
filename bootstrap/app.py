from __future__ import annotations

from config.database import get_connection_config
from pycobra.entity import CobraEntity
from pycobra.http.kernel import Kernel
from routes.web import router

try:
    from app.models import AppDbContext

    db: CobraEntity | None = AppDbContext(get_connection_config())
    db.ensure_created()
except ImportError:
    db = None

kernel = Kernel(router=router, db=db)
