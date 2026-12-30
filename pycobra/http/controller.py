from __future__ import annotations

from typing import TYPE_CHECKING, Any

from pycobra.http.response import JsonResponse, RedirectResponse, Response
from pycobra.view.engine import ViewEngine

if TYPE_CHECKING:
    from pycobra.entity.db_context import DbContext


class Controller:
    """Base Controller providing Laravel-style helpers and CobraEntity DbContext."""

    view_engine: ViewEngine | None = None
    db: DbContext | None = None

    def __init__(self, db: DbContext | None = None) -> None:
        if db is not None:
            self.db = db

    def view(self, template: str, data: dict[str, Any] | None = None, status: int = 200) -> Response:
        engine = self.view_engine or ViewEngine()
        html = engine.render(template, data or {})
        return Response(content=html, status=status)

    def json(self, data: Any, status: int = 200) -> JsonResponse:
        return JsonResponse(data=data, status=status)

    def redirect(self, url: str, status: int = 302) -> RedirectResponse:
        return RedirectResponse(url=url, status=status)
