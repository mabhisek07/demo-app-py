import unittest
from app import app

class AppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_login_page_loads(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_welcome_needs_login(self):
        res = self.client.get("/welcome")
        self.assertEqual(res.status_code, 302)

if __name__ == "__main__":
    unittest.main()
