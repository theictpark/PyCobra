from __future__ import annotations

import html
import re
from pathlib import Path
from typing import Any, Callable


class ViewEngine:
    """Lightweight Blade-inspired template engine for PyCobra."""

    def __init__(self, views_path: str | Path = "resources/views") -> None:
        self.views_path = Path(views_path)

    def resolve_path(self, template: str) -> Path:
        relative = template.replace(".", "/")
        if not relative.endswith(".html"):
            relative += ".html"
        return self.views_path / relative

    def render(self, template: str, data: dict[str, Any] | None = None) -> str:
        path = self.resolve_path(template)
        if not path.exists():
            raise FileNotFoundError(f"View [{template}] not found at {path}")
        source = path.read_text(encoding="utf-8")
        return self.render_string(source, data or {})

    def render_string(self, source: str, data: dict[str, Any]) -> str:
        # Handle @include('template.name') directives
        def replace_include(match: re.Match[str]) -> str:
            sub_template = match.group(1).strip()
            return self.render(sub_template, data)

        rendered = re.sub(r"@include\(\s*['\"](.+?)['\"]\s*\)", replace_include, source)

        # Handle raw output: {!! expr !!}
        def replace_raw(match: re.Match[str]) -> str:
            expr = match.group(1).strip()
            val = self._eval_expr(expr, data)
            return "" if val is None else str(val)

        # Handle escaped output: {{ expr }}
        def replace_escaped(match: re.Match[str]) -> str:
            expr = match.group(1).strip()
            val = self._eval_expr(expr, data)
            return "" if val is None else html.escape(str(val))

        rendered = re.sub(r"\{!!\s*(.+?)\s*!!\}", replace_raw, rendered)
        rendered = re.sub(r"\{\{\s*(.+?)\s*\}\}", replace_escaped, rendered)
        return rendered

    @staticmethod
    def _eval_expr(expr: str, data: dict[str, Any]) -> Any:
        parts = expr.split(".")
        current: Any = data.get(parts[0])
        for part in parts[1:]:
            if isinstance(current, dict):
                current = current.get(part)
            elif hasattr(current, part):
                current = getattr(current, part)
            else:
                return None
        return current


def view(template: str, data: dict[str, Any] | None = None, status: int = 200) -> Callable[..., Any]:
    """Return a route handler that renders the given view template."""
    from pycobra.http.response import Response

    def _handler() -> Response:
        html_content = ViewEngine().render(template, data or {})
        return Response(content=html_content, status=status)

    return _handler
