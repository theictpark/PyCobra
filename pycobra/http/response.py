from __future__ import annotations

import json
from typing import Any


class Response:
    """HTTP Response inspired by Laravel's Illuminate\\Http\\Response."""

    def __init__(
        self,
        content: str | bytes = "",
        status: int = 200,
        headers: dict[str, str] | None = None,
        content_type: str = "text/html; charset=utf-8",
    ) -> None:
        self.content = content
        self.status = status
        self.headers: dict[str, str] = {"Content-Type": content_type}
        if headers:
            self.headers.update(headers)

    def header(self, key: str, value: str) -> Response:
        self.headers[key] = value
        return self

    def body_bytes(self) -> bytes:
        if isinstance(self.content, bytes):
            return self.content
        return str(self.content).encode("utf-8")


class JsonResponse(Response):
    """JSON HTTP Response."""

    def __init__(
        self,
        data: Any,
        status: int = 200,
        headers: dict[str, str] | None = None,
    ) -> None:
        payload = json.dumps(data, ensure_ascii=False)
        super().__init__(
            content=payload,
            status=status,
            headers=headers,
            content_type="application/json; charset=utf-8",
        )


class RedirectResponse(Response):
    """HTTP Redirect Response."""

    def __init__(self, url: str, status: int = 302) -> None:
        super().__init__(content="", status=status, headers={"Location": url})
