from __future__ import annotations

import html
import re
from pathlib import Path
from typing import Any, Callable


class QuasarEngine:
    """Quasar — Blazor/Razor-inspired frontend template engine for PyCobra."""

    def __init__(self, views_path: str | Path = "resources/views") -> None:
        self.views_path = Path(views_path)

    def resolve_path(self, template: str) -> Path:
        relative = template.replace(".", "/")
        if relative.endswith((".loom.py", ".html")):
            return self.views_path / relative
        loom_path = self.views_path / f"{relative}.loom.py"
        if loom_path.exists():
            return loom_path
        return self.views_path / f"{relative}.html"

    def render(self, template: str, data: dict[str, Any] | None = None) -> str:
        path = self.resolve_path(template)
        if not path.exists():
            raise FileNotFoundError(f"View [{template}] not found at {path}")
        source = path.read_text(encoding="utf-8")
        return self.render_string(source, data or {})

    def render_string(self, source: str, data: dict[str, Any]) -> str:
        # Handle template mastering: @extends('layout.master') + @section('name') ... @endsection
        extends_match = re.match(r"^\s*@extends\(\s*['\"](.+?)['\"]\s*\)", source)
        if extends_match:
            layout_name = extends_match.group(1).strip()
            sections: dict[str, str] = {}
            for sec_match in re.finditer(r"@section\(\s*['\"](.+?)['\"]\s*\)(.*?)@endsection", source, flags=re.DOTALL):
                sections[sec_match.group(1).strip()] = sec_match.group(2)
            layout_path = self.resolve_path(layout_name)
            if not layout_path.exists():
                raise FileNotFoundError(f"Layout [{layout_name}] not found at {layout_path}")
            layout_source = layout_path.read_text(encoding="utf-8")
            source = re.sub(
                r"@yield\(\s*['\"](.+?)['\"]\s*\)",
                lambda m: sections.get(m.group(1).strip(), ""),
                layout_source,
            )

        # Execute Blazor/Razor-style @code { ... } or Blade-style @python ... @endpython blocks
        local_data = dict(data)

        def exec_python_block(match: re.Match[str]) -> str:
            code_block = match.group(1).strip()
            if code_block:
                exec(code_block, {}, local_data)
            return ""

        rendered = re.sub(r"@code\s*\{(.*?)\}", exec_python_block, source, flags=re.DOTALL)
        rendered = re.sub(r"@python\b(.*?)@endpython", exec_python_block, rendered, flags=re.DOTALL)

        # Handle @include('template.name') directives
        def replace_include(match: re.Match[str]) -> str:
            sub_template = match.group(1).strip()
            return self.render(sub_template, local_data)

        rendered = re.sub(r"@include\(\s*['\"](.+?)['\"]\s*\)", replace_include, rendered)

        # Handle Blazor-style @foreach (item in items) ... @endforeach
        def replace_foreach(match: re.Match[str]) -> str:
            var_name = match.group(1).strip()
            collection_expr = match.group(2).strip()
            body = match.group(3)
            items = self._eval_expr(collection_expr, local_data) or []
            chunks: list[str] = []
            for item in items:
                loop_data = {**local_data, var_name: item}
                chunks.append(self.render_string(body, loop_data))
            return "".join(chunks)

        rendered = re.sub(
            r"@foreach\s*\(\s*(\w+)\s+in\s+([\w.]+)\s*\)(.*?)@endforeach",
            replace_foreach,
            rendered,
            flags=re.DOTALL,
        )

        # Handle Blazor-style @if (cond) ... @else ... @endif
        def replace_if(match: re.Match[str]) -> str:
            cond_expr = match.group(1).strip()
            true_block = match.group(2)
            false_block = match.group(3) or ""
            cond_val = bool(self._eval_expr(cond_expr, local_data))
            return self.render_string(true_block if cond_val else false_block, local_data)

        rendered = re.sub(
            r"@if\s*\(\s*([\w.]+)\s*\)(.*?)(?:@else(.*?))?@endif",
            replace_if,
            rendered,
            flags=re.DOTALL,
        )

        # Handle raw output: {!! expr !!}
        def replace_raw(match: re.Match[str]) -> str:
            expr = match.group(1).strip()
            val = self._eval_expr(expr, local_data)
            return "" if val is None else str(val)

        # Handle escaped output: {{ expr }}
        def replace_escaped(match: re.Match[str]) -> str:
            expr = match.group(1).strip()
            val = self._eval_expr(expr, local_data)
            return "" if val is None else html.escape(str(val))

        rendered = re.sub(r"\{!!\s*(.+?)\s*!!\}", replace_raw, rendered)
        rendered = re.sub(r"\{\{\s*(.+?)\s*\}\}", replace_escaped, rendered)

        if "</body>" in rendered and "/static/quasar.js" not in rendered:
            rendered = rendered.replace("</body>", '    <script src="/static/quasar.js" defer></script>\n</body>')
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


ViewEngine = QuasarEngine


def view(template: str, data: dict[str, Any] | None = None, status: int = 200) -> Callable[..., Any]:
    """Return a route handler that renders the given view template."""
    from pycobra.http.response import Response

    def _handler() -> Response:
        html_content = QuasarEngine().render(template, data or {})
        return Response(content=html_content, status=status)

    return _handler
