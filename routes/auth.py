from __future__ import annotations

from app.http.controllers.auth.auth_controller import AuthController
from pycobra.http.router import Router


def register_auth_routes(router: Router) -> None:
    """Register Zephyr authentication routes."""
    router.get("/login", (AuthController, "login"), name="login")
    router.post("/login", (AuthController, "login"), name="login.store")
    router.get("/register", (AuthController, "register"), name="register")
    router.post("/register", (AuthController, "register"), name="register.store")
    router.get("/dashboard", (AuthController, "dashboard"), name="dashboard")
    router.post("/logout", (AuthController, "logout"), name="logout")
