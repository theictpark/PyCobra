from __future__ import annotations

from app.models.user_profile import UserProfile
from pycobra.auth.zephyr import get_auth_user_id
from pycobra.entity import ValidationError
from pycobra.http.controller import Controller
from pycobra.http.request import Request
from pycobra.http.response import Response


class ProfileController(Controller):
    """ASP.NET Core-style MVC Controller for UserProfile (One-to-One with User)."""

    # GET: /profile
    def show(self, request: Request) -> Response:
        user_id = get_auth_user_id(request)
        if not user_id or not self.db:
            return self.redirect("/login")

        user = self.db.users.where(lambda u: u.id == user_id).first_or_default()
        if user is None:
            return self.redirect("/login")

        profile = self.db.user_profiles.where(lambda p: p.user_id == user_id).first_or_default()
        if profile is None:
            profile = UserProfile(user_id=user_id)

        return self.view(
            "profile.show",
            {
                "user": user.to_dict(),
                "profile": profile.to_dict(),
                "notif_checked": "checked" if profile.notifications_enabled else "",
                "email_notif_checked": "checked" if profile.email_notifications else "",
                "tfa_checked": "checked" if profile.two_factor_enabled else "",
                "error": "",
                "success": "",
            },
        )

    # POST: /profile
    def update(self, request: Request) -> Response:
        user_id = get_auth_user_id(request)
        if not user_id or not self.db:
            return self.redirect("/login")

        user = self.db.users.where(lambda u: u.id == user_id).first_or_default()
        if user is None:
            return self.redirect("/login")

        profile = self.db.user_profiles.where(lambda p: p.user_id == user_id).first_or_default()
        is_new = profile is None
        if profile is None:
            profile = UserProfile(user_id=user_id)

        form = request.form()
        for field in (
            "username",
            "bio",
            "avatar_url",
            "cover_url",
            "phone",
            "date_of_birth",
            "gender",
            "website",
            "location",
            "timezone",
            "language",
            "theme",
        ):
            val = form.get(field)
            setattr(profile, field, val.strip() if isinstance(val, str) and val.strip() else None)

        profile.timezone = profile.timezone or "UTC"
        profile.language = profile.language or "en"
        profile.theme = profile.theme or "dark"
        profile.notifications_enabled = "notifications_enabled" in form
        profile.email_notifications = "email_notifications" in form
        profile.two_factor_enabled = "two_factor_enabled" in form

        try:
            profile.validate()
        except ValidationError as exc:
            first_err = next(iter(exc.errors.values()))[0]
            return self.view(
                "profile.show",
                {
                    "user": user.to_dict(),
                    "profile": profile.to_dict(),
                    "notif_checked": "checked" if profile.notifications_enabled else "",
                    "email_notif_checked": "checked" if profile.email_notifications else "",
                    "tfa_checked": "checked" if profile.two_factor_enabled else "",
                    "error": first_err,
                    "success": "",
                },
            )

        if is_new:
            self.db.user_profiles.add(profile)
        else:
            self.db.user_profiles.update(profile)
        self.db.save_changes()

        return self.view(
            "profile.show",
            {
                "user": user.to_dict(),
                "profile": profile.to_dict(),
                "notif_checked": "checked" if profile.notifications_enabled else "",
                "email_notif_checked": "checked" if profile.email_notifications else "",
                "tfa_checked": "checked" if profile.two_factor_enabled else "",
                "error": "",
                "success": "Profile updated successfully.",
            },
        )
