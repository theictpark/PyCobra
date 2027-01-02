from __future__ import annotations

from app.http.controllers.auth.auth_controller import AuthController
from app.http.controllers.auth.password_reset_controller import PasswordResetController
from app.http.controllers.auth.profile_controller import ProfileController
from pycobra.http.router import Router


def register_auth_routes(router: Router) -> None:
    """Register Zephyr authentication routes."""
    router.get("/login", (AuthController, "login"), name="login")
    router.post("/login", (AuthController, "login"), name="login.store")
    router.get("/register", (AuthController, "register"), name="register")
    router.post("/register", (AuthController, "register"), name="register.store")
    router.get("/forgot-password", (PasswordResetController, "forgot_password"), name="password.request")
    router.post("/forgot-password", (PasswordResetController, "forgot_password"), name="password.email")
    router.get("/reset-password/{token}", (PasswordResetController, "reset_password"), name="password.reset")
    router.post("/reset-password/{token}", (PasswordResetController, "reset_password"), name="password.store")
    router.get("/dashboard", (AuthController, "dashboard"), name="dashboard")
    router.get("/profile", (ProfileController, "show"), name="profile.show")
    router.post("/profile", (ProfileController, "update"), name="profile.update")
    router.post("/logout", (AuthController, "logout"), name="logout")
