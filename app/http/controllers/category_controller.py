from __future__ import annotations

from app.models.category import Category
from pycobra.entity import ValidationError
from pycobra.http.controller import Controller
from pycobra.http.request import Request
from pycobra.http.response import Response


class CategoryController(Controller):
    """ASP.NET Core-style MVC Controller for Category."""

    # GET: /categories
    def index(self, request: Request) -> Response:
        categories = self.db.categories.order_by(lambda c: c.sort_order).to_list() if self.db else []
        return self.view("category.index", {"categories": [c.to_dict() for c in categories]})

    # GET: /categories/details/{id}
    def details(self, request: Request, id: str) -> Response:
        if not self.db:
            return self.view("category.index", {"categories": [], "error": "Database not configured"})
        category = self.db.categories.where(lambda c: c.id == id).first_or_default()
        if category is None:
            return self.redirect("/categories")
        return self.view("category.details", {"category": category.to_dict()})

    # GET: /categories/create
    def create(self, request: Request) -> Response:
        if request.method == "GET":
            return self.view("category.create", {"errors": {}})

        if not self.db:
            return self.view("category.create", {"errors": {"db": ["Database not configured"]}})

        form = request.form() if hasattr(request, "form") else {}
        category = Category(
            name=form.get("name"),
            slug=form.get("slug"),
            description=form.get("description"),
            sort_order=int(form.get("sort_order") or 0),
            discount_rate=float(form.get("discount_rate") or 0.0),
            is_active=bool(form.get("is_active", True)),
        )
        try:
            category.validate()
        except ValidationError as exc:
            return self.view("category.create", {"errors": exc.errors, "old": form})

        self.db.categories.add(category)
        self.db.save_changes()
        return self.redirect("/categories")

    # GET/POST: /categories/edit/{id}
    def edit(self, request: Request, id: str) -> Response:
        if not self.db:
            return self.redirect("/categories")
        category = self.db.categories.where(lambda c: c.id == id).first_or_default()
        if category is None:
            return self.redirect("/categories")

        if request.method == "GET":
            return self.view(
                "category.edit",
                {
                    "category": category.to_dict(),
                    "checked_attr": "checked" if category.is_active else "",
                    "errors": {},
                },
            )

        form = request.form() if hasattr(request, "form") else {}
        for field in ("name", "slug", "description"):
            if field in form:
                setattr(category, field, form[field])
        if "sort_order" in form:
            category.sort_order = int(form["sort_order"] or 0)
        if "discount_rate" in form:
            category.discount_rate = float(form["discount_rate"] or 0.0)
        category.is_active = "is_active" in form

        try:
            category.validate()
        except ValidationError as exc:
            return self.view(
                "category.edit",
                {
                    "category": category.to_dict(),
                    "checked_attr": "checked" if category.is_active else "",
                    "errors": exc.errors,
                },
            )

        self.db.categories.update(category)
        self.db.save_changes()
        return self.redirect("/categories")

    # POST: /categories/delete/{id}
    def delete(self, request: Request, id: str) -> Response:
        if not self.db:
            return self.redirect("/categories")
        category = self.db.categories.where(lambda c: c.id == id).first_or_default()
        if category is not None:
            self.db.categories.remove(category)
            self.db.save_changes()
        return self.redirect("/categories")
