from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Callable

from pycobra.http.request import Request
from pycobra.http.response import Response

NextHandler = Callable[[Request], Response]


class Middleware(ABC):
    """Base HTTP Middleware."""

    @abstractmethod
    def handle(self, request: Request, next_handler: NextHandler) -> Response:
        raise NotImplementedError


def run_middleware_pipeline(
    request: Request,
    middlewares: list[Middleware],
    destination: NextHandler,
) -> Response:
    """Execute middlewares in order around the destination handler."""
    handler = destination
    for mw in reversed(middlewares):
        current_mw = mw
        current_next = handler

        def wrapped(req: Request, m: Middleware = current_mw, nxt: NextHandler = current_next) -> Response:
            return m.handle(req, nxt)

        handler = wrapped
    return handler(request)
