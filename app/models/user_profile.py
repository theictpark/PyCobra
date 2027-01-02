from __future__ import annotations

from datetime import date
from app.models.users import User
from pycobra.entity import Entity, Field, ForeignKey, timestamps


class UserProfile(Entity):
    __tablename__ = "user_profiles"

    # One-to-One relationship with User
    user_id: str = Field(required=True, max_length=36, unique=True)
    user: User | None = ForeignKey(User, "user_id")

    # Identity & Bio
    username: str | None = Field(required=False, min_length=3, max_length=50, unique=True)
    bio: str | None = Field(required=False, max_length=500)
    avatar_url: str | None = Field(required=False, max_length=255)
    cover_url: str | None = Field(required=False, max_length=255)

    # Personal Details
    phone: str | None = Field(required=False, max_length=30)
    date_of_birth: date | None = Field(required=False)
    gender: str | None = Field(required=False, max_length=20)
    website: str | None = Field(required=False, max_length=255)
    location: str | None = Field(required=False, max_length=120)

    # Localization & Preferences
    timezone: str = Field(default="UTC", required=False, max_length=64)
    language: str = Field(default="en", required=False, max_length=10)
    theme: str = Field(default="dark", required=False, max_length=20)

    # Notification & Security Settings
    notifications_enabled: bool = Field(default=True, required=False)
    email_notifications: bool = Field(default=True, required=False)
    two_factor_enabled: bool = Field(default=False, required=False)

    # Extensible JSON-like fields
    social_links: dict | None = Field(required=False)
    settings: dict | None = Field(required=False)

    timestamps()
