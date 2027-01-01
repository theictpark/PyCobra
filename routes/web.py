from __future__ import annotations

from app.http.controllers.category_controller import CategoryController
from app.http.controllers.home_controller import HomeController
from pycobra.http.router import Router
from pycobra.view.engine import view

router = Router()

router.get("/", (HomeController, "index"), name="home")
router.get("/post", view("post.index", {"title": "All Posts"}), name="post.index")
router.get("/users/{id}", (HomeController, "show_user"), name="users.show")

router.get("/categories", (CategoryController, "index"), name="categories.index")
router.get("/categories/details/{id}", (CategoryController, "details"), name="categories.details")
router.get("/categories/create", (CategoryController, "create"), name="categories.create")
router.post("/categories/create", (CategoryController, "create"), name="categories.store")
router.get("/categories/edit/{id}", (CategoryController, "edit"), name="categories.edit")
router.post("/categories/edit/{id}", (CategoryController, "edit"), name="categories.update")
router.post("/categories/delete/{id}", (CategoryController, "delete"), name="categories.delete")
