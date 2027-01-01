from __future__ import annotations

from app.models.user import User
from pycobra.entity import Entity, Field, ForeignKey, timestamps


class Post(Entity):
    title: str = Field(required=True, min_length=3, max_length=150)
    slug: str = Field(required=True, min_length=3, max_length=160)
    content: str = Field(required=True, min_length=10, max_length=10000)
    views: int = Field(required=False, min_value=0, max_value=1000000)
    rating: float = Field(required=False, min_value=0.0, max_value=5.0)
    is_published: bool = Field(required=False)

    # Many-to-One: Post -> User
    user_id: str | None = Field(required=False, max_length=36)
    author: User | None = ForeignKey(User, "user_id")

    timestamps()
