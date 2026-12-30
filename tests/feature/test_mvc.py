import unittest

from pycobra.http.kernel import Kernel
from pycobra.http.request import Request
from routes.web import router


class TestMVCEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.kernel = Kernel(router=router)

    def test_home_view_route(self) -> None:
        response = self.kernel.handle(Request(method="GET", path="/"))
        self.assertEqual(response.status, 200)
        self.assertIn("Welcome to PyCobra", str(response.content))

    def test_route_param_json_response(self) -> None:
        response = self.kernel.handle(Request(method="GET", path="/users/42"))
        self.assertEqual(response.status, 200)
        self.assertIn('"user_id": "42"', str(response.content))

    def test_not_found(self) -> None:
        response = self.kernel.handle(Request(method="GET", path="/missing"))
        self.assertEqual(response.status, 404)


if __name__ == "__main__":
    unittest.main()
