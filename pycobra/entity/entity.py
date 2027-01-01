from __future__ import annotations

import sys
import uuid
from datetime import datetime, timezone
from typing import Any, get_type_hints

from pycobra.entity.relations import ForeignKey, HasMany, ManyToMany
from pycobra.entity.validation import Field, ValidationError


class Entity:
    """Base Entity class for CobraEntity (EF Core-inspired)."""

    __tablename__: str = ""
    id: str = ""

    def __init__(self, **kwargs: Any) -> None:
        hints = self.get_columns()
        for col in hints:
            if col == "id":
                setattr(self, "id", kwargs.get("id") or str(uuid.uuid4()))
                continue
            if col in ("created_at", "updated_at"):
                now = datetime.now(timezone.utc).isoformat()
                setattr(self, col, kwargs.get(col) or now)
                continue
            raw_attr = getattr(type(self), col, None)
            default = raw_attr.default if isinstance(raw_attr, Field) else raw_attr
            setattr(self, col, kwargs.get(col, default))

    def validate(self) -> None:
        """Validate all Field-annotated properties on this entity."""
        errors: dict[str, list[str]] = {}
        for col in self.get_columns():
            raw_attr = getattr(type(self), col, None)
            if isinstance(raw_attr, Field):
                col_errors = raw_attr.validate(getattr(self, col, None))
                if col_errors:
                    errors[col] = col_errors
        if errors:
            raise ValidationError(errors)

    @classmethod
    def table_name(cls) -> str:
        if cls.__tablename__:
            return cls.__tablename__
        name = cls.__name__.lower()
        return name if name.endswith("s") else f"{name}s"

    @classmethod
    def get_relations(cls) -> dict[str, ForeignKey | HasMany | ManyToMany]:
        relations: dict[str, ForeignKey | HasMany | ManyToMany] = {}
        for base in reversed(cls.__mro__):
            for name, attr in base.__dict__.items():
                if isinstance(attr, (ForeignKey, HasMany, ManyToMany)):
                    relations[name] = attr
        return relations

    @classmethod
    def get_columns(cls) -> dict[str, Any]:
        relations = cls.get_relations()
        try:
            hints = get_type_hints(cls)
        except NameError:
            hints = {}
            for base in reversed(cls.__mro__):
                hints.update(getattr(base, "__annotations__", {}))
        return {
            k: v
            for k, v in hints.items()
            if not k.startswith("_") and k not in relations
        }

    def to_dict(self) -> dict[str, Any]:
        return {col: getattr(self, col, None) for col in self.get_columns()}

    def __repr__(self) -> str:
        attrs = ", ".join(f"{k}={v!r}" for k, v in self.to_dict().items())
        return f"{type(self).__name__}({attrs})"


def timestamps() -> None:
    """Add created_at and updated_at timestamp columns to an Entity class."""
    frame = sys._getframe(1)
    ns = frame.f_locals
    annotations = ns.setdefault("__annotations__", {})
    annotations["created_at"] = "str | None"
    annotations["updated_at"] = "str | None"
    ns["created_at"] = Field(required=False, max_length=64)
    ns["updated_at"] = Field(required=False, max_length=64)
