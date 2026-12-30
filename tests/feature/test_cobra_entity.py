import unittest

from pycobra.entity import CobraEntity, DbSet, Entity, ForeignKey, HasMany
from pycobra.http.controller import Controller
from pycobra.http.kernel import Kernel
from pycobra.http.request import Request
from pycobra.http.response import Response
from pycobra.http.router import Router


class Author(Entity):
    name: str
    articles: list["Article"] = HasMany(None, "author_id")  # type: ignore[arg-type]


class Article(Entity):
    title: str
    author_id: int
    author: Author | None = ForeignKey(Author, "author_id")


Author.articles.target = Article


class BlogDbContext(CobraEntity):
    authors: DbSet[Author]
    articles: DbSet[Article]


class Post(Entity):
    title: str
    views: int = 0


class AppDbContext(CobraEntity):
    posts: DbSet[Post]


class PostController(Controller):
    def index(self, request: Request) -> Response:
        popular = (
            self.db.posts
            .where(lambda p: p.views >= 10)
            .order_by_descending(lambda p: p.views)
            .select(lambda p: p.to_dict())
            .to_list()
        )
        return self.json({"posts": popular})


class TestCobraEntity(unittest.TestCase):
    def setUp(self) -> None:
        self.db = AppDbContext(":memory:")
        self.db.ensure_created()

    def tearDown(self) -> None:
        self.db.close()

    def test_crud_and_py_linq(self) -> None:
        p1 = Post(title="First Post", views=5)
        p2 = Post(title="Second Post", views=25)
        p3 = Post(title="Third Post", views=15)
        self.db.posts.add_range([p1, p2, p3])
        self.db.save_changes()

        self.assertEqual(self.db.posts.count(), 3)
        found = self.db.posts.find(p2.id)
        self.assertIsNotNone(found)
        self.assertEqual(found.title, "Second Post")

        # Update
        found.views = 50
        self.db.posts.update(found)
        self.db.save_changes()
        self.assertEqual(self.db.posts.find(p2.id).views, 50)

        # Delete
        self.db.posts.remove(p1)
        self.db.save_changes()
        self.assertEqual(self.db.posts.count(), 2)

    def test_mvc_integration_with_cobra_entity(self) -> None:
        self.db.posts.add_range([
            Post(title="Low", views=2),
            Post(title="Top", views=100),
            Post(title="Mid", views=20),
        ])
        self.db.save_changes()

        router = Router()
        router.get("/posts", (PostController, "index"))
        kernel = Kernel(router=router, db=self.db)

        res = kernel.handle(Request(method="GET", path="/posts"))
        self.assertEqual(res.status, 200)
        body = str(res.content)
        self.assertIn("Top", body)
        self.assertIn("Mid", body)
        self.assertNotIn("Low", body)

    def test_navigation_properties_include(self) -> None:
        blog_db = BlogDbContext(":memory:")
        blog_db.ensure_created()
        try:
            a1 = Author(name="Alice")
            blog_db.authors.add(a1)
            blog_db.save_changes()

            blog_db.articles.add_range([
                Article(title="EF Core in Python", author_id=a1.id),
                Article(title="PyCobra Guide", author_id=a1.id),
            ])
            blog_db.save_changes()

            articles = blog_db.articles.include("author").to_list()
            self.assertEqual(len(articles), 2)
            self.assertIsNotNone(articles[0].author)
            self.assertEqual(articles[0].author.name, "Alice")

            authors = blog_db.authors.include("articles").to_list()
            self.assertEqual(len(authors), 1)
            self.assertEqual(len(authors[0].articles), 2)
            self.assertEqual(authors[0].articles[0].title, "EF Core in Python")
        finally:
            blog_db.close()


if __name__ == "__main__":
    unittest.main()
