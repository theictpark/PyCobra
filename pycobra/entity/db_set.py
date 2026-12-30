from __future__ import annotations

from typing import TYPE_CHECKING, Any, Callable, Generic, TypeVar

from py_linq import Enumerable

from pycobra.entity.entity import Entity
from pycobra.entity.relations import ForeignKey, HasMany, ManyToMany

if TYPE_CHECKING:
    from pycobra.entity.db_context import DbContext

T = TypeVar("T", bound=Entity)


class DbSet(Generic[T]):
    """EF Core-inspired DbSet powered by py-linq Enumerable."""

    def __init__(
        self,
        entity_type: type[T],
        context: DbContext,
        includes: list[str] | None = None,
    ) -> None:
        self.entity_type = entity_type
        self._context = context
        self._includes: list[str] = includes or []

    def include(self, relation_name: str) -> DbSet[T]:
        """Eagerly load a navigation property (EF Core-style Include)."""
        return DbSet(
            self.entity_type,
            self._context,
            includes=[*self._includes, relation_name],
        )

    def _load_all(self) -> list[T]:
        entities = self._context._fetch_all(self.entity_type)
        if not self._includes or not entities:
            return entities

        relations = self.entity_type.get_relations()
        for rel_name in self._includes:
            rel = relations.get(rel_name)
            if rel is None:
                raise KeyError(
                    f"Relation '{rel_name}' not found on {self.entity_type.__name__}"
                )

            related_rows = self._context._fetch_all(rel.target)
            if isinstance(rel, ForeignKey):
                by_id = {row.id: row for row in related_rows}
                for entity in entities:
                    fk_val = getattr(entity, rel.foreign_key, None)
                    setattr(entity, rel_name, by_id.get(fk_val))
            elif isinstance(rel, HasMany):
                grouped: dict[Any, list[Any]] = {}
                for row in related_rows:
                    fk_val = getattr(row, rel.foreign_key, None)
                    grouped.setdefault(fk_val, []).append(row)
                for entity in entities:
                    setattr(entity, rel_name, grouped.get(entity.id, []))
            elif isinstance(rel, ManyToMany):
                join_rows = self._context._fetch_all(rel.through)
                by_id = {row.id: row for row in related_rows}
                grouped_m2m: dict[Any, list[Any]] = {}
                for j in join_rows:
                    l_val = getattr(j, rel.local_key, None)
                    r_val = getattr(j, rel.remote_key, None)
                    target_obj = by_id.get(r_val)
                    if target_obj is not None:
                        grouped_m2m.setdefault(l_val, []).append(target_obj)
                for entity in entities:
                    setattr(entity, rel_name, grouped_m2m.get(entity.id, []))

        return entities

    def as_enumerable(self) -> Enumerable:
        return Enumerable(self._load_all())

    # --- Change Tracking ---
    def add(self, entity: T) -> T:
        self._context._track_added(entity)
        return entity

    def add_range(self, entities: list[T]) -> None:
        for entity in entities:
            self.add(entity)

    def update(self, entity: T) -> T:
        self._context._track_modified(entity)
        return entity

    def remove(self, entity: T) -> None:
        self._context._track_deleted(entity)

    def find(self, entity_id: int) -> T | None:
        return self.as_enumerable().first_or_default(lambda e: e.id == entity_id)

    # --- py-linq Query Methods ---
    def where(self, predicate: Callable[[T], bool]) -> Enumerable:
        return self.as_enumerable().where(predicate)

    def select(self, selector: Callable[[T], Any]) -> Enumerable:
        return self.as_enumerable().select(selector)

    def order_by(self, key_selector: Callable[[T], Any]) -> Enumerable:
        return self.as_enumerable().order_by(key_selector)

    def order_by_descending(self, key_selector: Callable[[T], Any]) -> Enumerable:
        return self.as_enumerable().order_by_descending(key_selector)

    def first_or_default(self, predicate: Callable[[T], bool] | None = None) -> T | None:
        enum = self.as_enumerable()
        return enum.first_or_default(predicate) if predicate else enum.first_or_default()

    def single_or_default(self, predicate: Callable[[T], bool] | None = None) -> T | None:
        enum = self.as_enumerable()
        return enum.single_or_default(predicate) if predicate else enum.single_or_default()

    def any(self, predicate: Callable[[T], bool] | None = None) -> bool:
        enum = self.as_enumerable()
        return enum.any(predicate) if predicate else enum.any()

    def count(self, predicate: Callable[[T], bool] | None = None) -> int:
        enum = self.as_enumerable()
        return enum.count(predicate) if predicate else enum.count()

    def to_list(self) -> list[T]:
        return self._load_all()
