from __future__ import annotations

import secrets
from datetime import datetime, timezone

from app.models.users import PasswordResetToken
from pycobra.auth.zephyr import hash_password
from pycobra.http.controller import Controller
from pycobra.http.request import Request
from pycobra.http.response import Response


class PasswordResetController(Controller):
    """Laravel Breeze-style Password Reset Controller."""

    # GET/POST: /forgot-password
    def forgot_password(self, request: Request) -> Response:
        if request.method == "GET":
            return self.view("auth.forgot_password", {"error": "", "reset_token": ""})

        if not self.db:
            return self.view("auth.forgot_password", {"error": "Database not configured.", "reset_token": ""})

        form = request.form()
        email = str(form.get("email", "")).strip().lower()
        user = self.db.users.where(lambda u: u.email.lower() == email).first_or_default()
        if user is None:
            return self.view("auth.forgot_password", {"error": "We can't find a user with that email address.", "reset_token": ""})

        token = secrets.token_urlsafe(32)
        existing = self.db.password_reset_tokens.where(lambda t: t.email.lower() == email).first_or_default()
        if existing is not None:
            self.db.password_reset_tokens.remove(existing)
            self.db.save_changes()

        reset_record = PasswordResetToken(
            email=email,
            token=token,
            created_at=datetime.now(timezone.utc),
        )
        self.db.password_reset_tokens.add(reset_record)
        self.db.save_changes()

        return self.view(
            "auth.forgot_password",
            {
                "error": "",
                "reset_token": token,
            },
        )

    # GET/POST: /reset-password/{token}
    def reset_password(self, request: Request, token: str = "") -> Response:
        if request.method == "GET":
            return self.view("auth.reset_password", {"token": token, "error": ""})

        if not self.db:
            return self.view("auth.reset_password", {"token": token, "error": "Database not configured."})

        form = request.form()
        email = str(form.get("email", "")).strip().lower()
        form_token = str(form.get("token", token)).strip()
        password = str(form.get("password", ""))
        confirm = str(form.get("password_confirmation", ""))

        if password != confirm or len(password) < 6:
            return self.view("auth.reset_password", {"token": form_token, "error": "Passwords must match and be at least 6 characters."})

        record = self.db.password_reset_tokens.where(
            lambda t: t.email.lower() == email and t.token == form_token
        ).first_or_default()
        if record is None:
            return self.view("auth.reset_password", {"token": form_token, "error": "Invalid or expired reset token."})

        user = self.db.users.where(lambda u: u.email.lower() == email).first_or_default()
        if user is None:
            return self.view("auth.reset_password", {"token": form_token, "error": "User not found."})

        user.password = hash_password(password)
        self.db.users.update(user)
        self.db.password_reset_tokens.remove(record)
        self.db.save_changes()

        return self.redirect("/login")
