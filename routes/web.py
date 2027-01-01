from __future__ import annotations

from app.http.controllers.home_controller import HomeController
from pycobra.http.router import Router
from pycobra.view.engine import view
from routes.auth import register_auth_routes

router = Router()

router.get("/", (HomeController, "index"), name="home")
router.get("/users/{id}", (HomeController, "show_user"), name="users.show")

register_auth_routes(router)
