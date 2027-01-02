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
    router.get("/verify-email", (AuthController, "verify_email"), name="verification.notice")
    router.post("/verify-email", (AuthController, "verify_email"), name="verification.send")
    router.get("/confirm-password", (AuthController, "confirm_password"), name="password.confirm")
    router.post("/confirm-password", (AuthController, "confirm_password"), name="password.confirm.store")
    router.get("/profile", (ProfileController, "show"), name="profile.show")
    router.post("/profile", (ProfileController, "update"), name="profile.update")
    router.get("/settings/password", (ProfileController, "password_settings"), name="settings.password")
    router.post("/settings/password", (ProfileController, "password_settings"), name="settings.password.update")
    router.get("/settings/appearance", (ProfileController, "appearance_settings"), name="settings.appearance")
    router.post("/settings/appearance", (ProfileController, "appearance_settings"), name="settings.appearance.update")
    router.post("/logout", (AuthController, "logout"), name="logout")
