from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Callable

from pycobra.http.middleware import Middleware
from pycobra.http.request import Request
from pycobra.http.response import JsonResponse, Response

ActionType = Callable[..., Any] | tuple[type, str]


@dataclass
class Route:
    method: str
    uri: str
    action: ActionType
    name: str | None = None
    middlewares: list[Middleware] = field(default_factory=list)
    _pattern: re.Pattern[str] = field(init=False, repr=False)
    _param_names: list[str] = field(init=False, repr=False)

    def __post_init__(self) -> None:
        self._param_names = re.findall(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", self.uri)
        regex = re.sub(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", r"(?P<\1>[^/]+)", self.uri)
        self._pattern = re.compile(f"^{regex}$")

    def match(self, method: str, path: str) -> dict[str, str] | None:
        if self.method != method.upper():
            return None
        matched = self._pattern.match(path)
        if not matched:
            return None
        return matched.groupdict()

    def middleware(self, *mws: Middleware) -> Route:
        self.middlewares.extend(mws)
        return self


class Router:
    """Laravel-inspired HTTP Router."""

    def __init__(self) -> None:
        self.routes: list[Route] = []
        self._named_routes: dict[str, Route] = {}
        self._prefix: str = ""
        self._group_middlewares: list[Middleware] = []

    def _normalize_uri(self, uri: str) -> str:
        combined = f"{self._prefix.rstrip('/')}/{uri.lstrip('/')}"
        normalized = "/" + combined.strip("/")
        return "/" if normalized == "/" else normalized

    def add_route(
        self,
        method: str,
        uri: str,
        action: ActionType,
        name: str | None = None,
    ) -> Route:
        route = Route(
            method=method.upper(),
            uri=self._normalize_uri(uri),
            action=action,
            name=name,
            middlewares=list(self._group_middlewares),
        )
        self.routes.append(route)
        if name:
            self._named_routes[name] = route
        return route

    def get(self, uri: str, action: ActionType, name: str | None = None) -> Route:
        return self.add_route("GET", uri, action, name=name)

    def post(self, uri: str, action: ActionType, name: str | None = None) -> Route:
        return self.add_route("POST", uri, action, name=name)

    def put(self, uri: str, action: ActionType, name: str | None = None) -> Route:
        return self.add_route("PUT", uri, action, name=name)

    def patch(self, uri: str, action: ActionType, name: str | None = None) -> Route:
        return self.add_route("PATCH", uri, action, name=name)

    def delete(self, uri: str, action: ActionType, name: str | None = None) -> Route:
        return self.add_route("DELETE", uri, action, name=name)

    def group(
        self,
        prefix: str = "",
        middleware: list[Middleware] | None = None,
        callback: Callable[[Router], None] | None = None,
    ) -> None:
        prev_prefix = self._prefix
        prev_mws = list(self._group_middlewares)

        self._prefix = f"{prev_prefix.rstrip('/')}/{prefix.strip('/')}" if prefix else prev_prefix
        if middleware:
            self._group_middlewares.extend(middleware)

        try:
            if callback:
                callback(self)
        finally:
            self._prefix = prev_prefix
            self._group_middlewares = prev_mws

    def resolve(self, request: Request) -> tuple[Route, dict[str, str]] | None:
        path = "/" + request.path.strip("/") if request.path != "/" else "/"
        for route in self.routes:
            params = route.match(request.method, path)
            if params is not None:
                return route, params
        return None

    def url(self, name: str, **params: Any) -> str:
        route = self._named_routes.get(name)
        if not route:
            raise KeyError(f"Route '{name}' not found.")
        uri = route.uri
        for key, value in params.items():
            uri = uri.replace(f"{{{key}}}", str(value))
        return uri

    @staticmethod
    def to_response(result: Any) -> Response:
        if isinstance(result, Response):
            return result
        if isinstance(result, (dict, list)):
            return JsonResponse(result)
        return Response(content="" if result is None else str(result))
