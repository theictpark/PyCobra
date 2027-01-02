from __future__ import annotations

from app.models.users import User
from pycobra.auth.zephyr import (
    clear_auth_cookie,
    get_auth_user_id,
    hash_password,
    set_auth_cookie,
    verify_password,
)
from pycobra.entity import ValidationError
from pycobra.http.controller import Controller
from pycobra.http.request import Request
from pycobra.http.response import Response


class AuthController(Controller):
    """Zephyr — Minimal ASP.NET Core MVC-style Auth Controller with py_linq."""

    # GET/POST: /login
    def login(self, request: Request) -> Response:
        if request.method == "GET":
            if get_auth_user_id(request):
                return self.redirect("/dashboard")
            return self.view("auth.login", {"error": ""})

        if not self.db:
            return self.view("auth.login", {"error": "Database not configured."})

        form = request.form()
        email = str(form.get("email", "")).strip().lower()
        password = str(form.get("password", ""))

        user = self.db.users.where(lambda u: u.email.lower() == email).first_or_default()
        if user is None or not verify_password(password, user.password):
            return self.view("auth.login", {"error": "Invalid email or password."})
        if not user.is_active:
            return self.view("auth.login", {"error": "Your account is inactive."})

        return set_auth_cookie(self.redirect("/dashboard"), user.id)

    # GET/POST: /register
    def register(self, request: Request) -> Response:
        if request.method == "GET":
            if get_auth_user_id(request):
                return self.redirect("/dashboard")
            return self.view("auth.register", {"error": ""})

        if not self.db:
            return self.view("auth.register", {"error": "Database not configured."})

        form = request.form()
        name = str(form.get("name", "")).strip()
        email = str(form.get("email", "")).strip().lower()
        password = str(form.get("password", ""))
        confirm = str(form.get("password_confirmation", ""))

        if password != confirm:
            return self.view("auth.register", {"error": "Passwords do not match."})

        existing = self.db.users.where(lambda u: u.email.lower() == email).first_or_default()
        if existing is not None:
            return self.view("auth.register", {"error": "Email is already registered."})

        user = User(name=name, email=email, password=password, is_admin=False, is_active=True)
        try:
            user.validate()
        except ValidationError as exc:
            first_err = next(iter(exc.errors.values()))[0]
            return self.view("auth.register", {"error": first_err})

        user.password = hash_password(password)
        self.db.users.add(user)
        self.db.save_changes()

        return set_auth_cookie(self.redirect("/dashboard"), user.id)

    # GET: /dashboard
    def dashboard(self, request: Request) -> Response:
        user_id = get_auth_user_id(request)
        if not user_id or not self.db:
            return self.redirect("/login")

        user = self.db.users.where(lambda u: u.id == user_id).first_or_default()
        if user is None:
            return clear_auth_cookie(self.redirect("/login"))

        return self.view("dashboard", {"user": user.to_dict()})

    # POST: /logout
    def logout(self, request: Request) -> Response:
        return clear_auth_cookie(self.redirect("/login"))

    # GET/POST: /verify-email
    def verify_email(self, request: Request) -> Response:
        user_id = get_auth_user_id(request)
        if not user_id:
            return self.redirect("/login")
        status = "A new verification link has been sent to your email address." if request.method == "POST" else ""
        return self.view("auth.verify_email", {"status": status})

    # GET/POST: /confirm-password
    def confirm_password(self, request: Request) -> Response:
        user_id = get_auth_user_id(request)
        if not user_id or not self.db:
            return self.redirect("/login")
        if request.method == "GET":
            return self.view("auth.confirm_password", {"error": ""})

        password = str(request.form().get("password", ""))
        user = self.db.users.where(lambda u: u.id == user_id).first_or_default()
        if user is None or not verify_password(password, user.password):
            return self.view("auth.confirm_password", {"error": "The provided password is incorrect."})
        return self.redirect("/dashboard")
