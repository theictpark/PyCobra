from __future__ import annotations

from pycobra.entity import Entity, Field, timestamps


class Category(Entity):
    name: str = Field(required=True, min_length=2, max_length=100)
    slug: str = Field(required=True, min_length=2, max_length=120)

    timestamps()
