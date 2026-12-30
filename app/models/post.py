from __future__ import annotations

from pycobra.entity import Entity, Field, ForeignKey, ManyToMany
from app.models.category import Category, PostCategory
from app.models.user import User


class Post(Entity):
    title: str = Field(required=True, min_length=3, max_length=150)
    body: str = Field(default="")
    views: int = Field(default=0, min_value=0)
    user_id: str = Field(required=True)

    # Many-to-One: Post -> User
    user: User | None = ForeignKey(User, "user_id")

    # Many-to-Many: Post <-> Categories
    categories: list[Category] = ManyToMany(Category, PostCategory, "post_id", "category_id")
