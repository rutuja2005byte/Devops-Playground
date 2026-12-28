import unittest
from unittest.mock import patch
from app import app

class AppTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        result = self.client.get("/")
        self.assertEqual(result.status_code, 200)
        self.assertIn("version", result.json)
        self.assertIn("instance", result.json)

    def test_health(self):
        result = self.client.get("/health")
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.json["status"], "healthy")

    @patch.dict("os.environ", {"COSMOS_ENDPOINT": "", "COSMOS_KEY": ""})
    def test_database_not_configured(self):
        result = self.client.get("/message")
        self.assertEqual(result.status_code, 200)
        self.assertIn("not connected", result.json["message"])

if __name__ == "__main__":
    unittest.main()
