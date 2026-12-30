from __future__ import annotations

import inspect
import mimetypes
from http import HTTPStatus
from pathlib import Path
from typing import Any, Callable

from pycobra.entity.db_context import DbContext
from pycobra.http.middleware import Middleware, run_middleware_pipeline
from pycobra.http.request import Request
from pycobra.http.response import Response
from pycobra.http.router import Router


class Kernel:
    """HTTP Kernel that dispatches requests through middleware and router."""

    def __init__(
        self,
        router: Router,
        middlewares: list[Middleware] | None = None,
        db: DbContext | None = None,
    ) -> None:
        self.router = router
        self.middlewares = middlewares or []
        self.db = db

    def handle(self, request: Request) -> Response:
        try:
            return run_middleware_pipeline(request, self.middlewares, self._dispatch_to_router)
        except Exception as exc:
            return Response(
                content=f"<h1>500 Internal Server Error</h1><p>{exc}</p>",
                status=500,
            )

    def _dispatch_to_router(self, request: Request) -> Response:
        if request.method == "GET" and request.path.startswith("/static/"):
            rel_path = request.path[len("/static/"):].lstrip("/")
            static_file = (Path("resources/static") / rel_path).resolve()
            static_root = Path("resources/static").resolve()
            if static_file.is_file() and str(static_file).startswith(str(static_root)):
                mime_type, _ = mimetypes.guess_type(str(static_file))
                return Response(
                    content=static_file.read_bytes(),
                    status=200,
                    content_type=mime_type or "application/octet-stream",
                )
            return Response(content="<h1>404 Not Found</h1>", status=404)

        resolved = self.router.resolve(request)
        if not resolved:
            return Response(content="<h1>404 Not Found</h1>", status=404)

        route, params = resolved
        request.route_params = params

        def call_action(req: Request) -> Response:
            action = route.action
            if isinstance(action, tuple):
                controller_cls, method_name = action
                controller = controller_cls()
                if hasattr(controller, "db") and controller.db is None:
                    controller.db = self.db
                handler = getattr(controller, method_name)
            else:
                handler = action

            sig = inspect.signature(handler)
            kwargs: dict[str, Any] = {}
            for param_name, param in sig.parameters.items():
                if param_name == "request" or param.annotation is Request:
                    kwargs[param_name] = req
                elif param_name == "db" or (
                    isinstance(param.annotation, type) and issubclass(param.annotation, DbContext)
                ):
                    kwargs[param_name] = self.db
                elif param_name in params:
                    kwargs[param_name] = params[param_name]

            result = handler(**kwargs)
            return self.router.to_response(result)

        return run_middleware_pipeline(request, route.middlewares, call_action)

    def __call__(self, environ: dict[str, Any], start_response: Callable[..., Any]) -> list[bytes]:
        """WSGI entry point."""
        request = Request.from_environ(environ)
        response = self.handle(request)
        reason = HTTPStatus(response.status).phrase
        status_line = f"{response.status} {reason}"
        headers = list(response.headers.items())
        start_response(status_line, headers)
        return [response.body_bytes()]
