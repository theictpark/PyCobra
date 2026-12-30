from __future__ import annotations

from app.http.controllers.home_controller import HomeController
from pycobra.http.router import Router
from pycobra.view.engine import view

router = Router()

router.get("/", (HomeController, "index"), name="home")
router.get("/post", view("post.index", {"title": "All Posts"}), name="post.index")
router.get("/users/{id}", (HomeController, "show_user"), name="users.show")
