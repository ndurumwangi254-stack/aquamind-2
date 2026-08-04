import unittest

from server.app import create_app


class CorsPreflightTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()

    def test_preflight_for_vercel_origin_returns_allow_origin_header(self):
        response = self.client.options(
            "/api/logs/",
            headers={
                "Origin": "https://aquamind-3.vercel.app",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "Content-Type,Authorization",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers.get("Access-Control-Allow-Origin"), "https://aquamind-3.vercel.app")
        self.assertIn("Authorization", response.headers.get("Access-Control-Allow-Headers", ""))
        self.assertIn("POST", response.headers.get("Access-Control-Allow-Methods", ""))


if __name__ == "__main__":
    unittest.main()
