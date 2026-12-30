from __future__ import annotations

from typing import TYPE_CHECKING
from pycobra.entity import Entity, Field, HasMany

if TYPE_CHECKING:
    from app.models.post import Post


class User(Entity):
    name: str = Field(required=True, min_length=2, max_length=80)
    email: str = Field(required=True, max_length=120)

    # One-to-Many: User -> Posts
    posts: list[Post] = HasMany(None, "user_id")  # type: ignore[arg-type]
