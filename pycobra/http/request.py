from __future__ import annotations

import json
from typing import Any
from urllib.parse import parse_qs


class Request:
    """HTTP Request wrapper inspired by Laravel's Illuminate\\Http\\Request."""

    def __init__(
        self,
        method: str = "GET",
        path: str = "/",
        query: dict[str, list[str]] | None = None,
        headers: dict[str, str] | None = None,
        body: bytes = b"",
    ) -> None:
        self.method = method.upper()
        self.path = path or "/"
        self._query = query or {}
        self.headers = {k.lower(): v for k, v in (headers or {}).items()}
        self.body = body
        self.route_params: dict[str, Any] = {}

    @classmethod
    def from_environ(cls, environ: dict[str, Any]) -> Request:
        """Create a Request from a WSGI environ dictionary."""
        method = environ.get("REQUEST_METHOD", "GET").upper()
        path = environ.get("PATH_INFO", "/") or "/"
        query = parse_qs(environ.get("QUERY_STRING", ""), keep_blank_values=True)

        headers: dict[str, str] = {}
        for key, value in environ.items():
            if key.startswith("HTTP_"):
                header_name = key[5:].replace("_", "-").lower()
                headers[header_name] = str(value)
        if "CONTENT_TYPE" in environ:
            headers["content-type"] = str(environ["CONTENT_TYPE"])

        try:
            content_length = int(environ.get("CONTENT_LENGTH") or 0)
        except ValueError:
            content_length = 0

        wsgi_input = environ.get("wsgi.input")
        body = wsgi_input.read(content_length) if wsgi_input and content_length > 0 else b""
        return cls(method=method, path=path, query=query, headers=headers, body=body)

    def query(self, key: str, default: Any = None) -> Any:
        values = self._query.get(key)
        if not values:
            return default
        return values[0] if len(values) == 1 else values

    def json(self) -> Any:
        if not self.body:
            return {}
        return json.loads(self.body.decode("utf-8"))

    def form(self) -> dict[str, Any]:
        if not self.body:
            return {}
        parsed = parse_qs(self.body.decode("utf-8"), keep_blank_values=True)
        return {k: v[0] if len(v) == 1 else v for k, v in parsed.items()}

    def input(self, key: str, default: Any = None) -> Any:
        content_type = self.headers.get("content-type", "")
        if "application/json" in content_type:
            data = self.json()
            if isinstance(data, dict) and key in data:
                return data[key]
        else:
            form_data = self.form()
            if key in form_data:
                return form_data[key]
        return self.query(key, default)

    def header(self, key: str, default: str | None = None) -> str | None:
        return self.headers.get(key.lower(), default)
