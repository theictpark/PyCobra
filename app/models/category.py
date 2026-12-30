from __future__ import annotations

from typing import TYPE_CHECKING

from pycobra.entity import Entity, Field, ManyToMany

if TYPE_CHECKING:
    from app.models.post import Post


class PostCategory(Entity):
    """Join/Pivot Entity for Post <-> Category Many-to-Many."""

    post_id: str = Field(required=True)
    category_id: str = Field(required=True)


class Category(Entity):
    name: str = Field(required=True, min_length=2, max_length=60)

    # Many-to-Many: Category <-> Posts
    posts: list[Post] = ManyToMany(None, PostCategory, "category_id", "post_id")  # type: ignore[arg-type]
