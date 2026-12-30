from __future__ import annotations

from pycobra.http.controller import Controller
from pycobra.http.request import Request
from pycobra.http.response import Response


class HomeController(Controller):
    def index(self, request: Request) -> Response:
        return self.view("welcome", {
            "app_name": "PyCobra",
            "tagline": "Laravel-inspired Python MVC Framework",
        })

    def show_user(self, request: Request, id: str) -> Response:
        return self.json({"user_id": id, "method": request.method})
