from __future__ import annotations

from pycobra.http.controller import Controller
from pycobra.http.request import Request
from pycobra.http.response import Response


class PostController(Controller):
    def index(self, request: Request) -> Response:
        return self.json({"controller": "PostController", "method": request.method})
