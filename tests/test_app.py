import unittest

from app import response_for_path


class ResponseForPathTest(unittest.TestCase):
    def test_root_response_identifies_service(self):
        status, payload = response_for_path("/")

        self.assertEqual(status, 200)
        self.assertEqual(payload["service"], "corpus-dev-container-pixi")

    def test_healthz_response_is_ok(self):
        status, payload = response_for_path("/healthz")

        self.assertEqual(status, 200)
        self.assertEqual(payload, {"ok": True})

    def test_unknown_path_is_not_found(self):
        status, payload = response_for_path("/missing")

        self.assertEqual(status, 404)
        self.assertEqual(payload, {"error": "not found"})


if __name__ == "__main__":
    unittest.main()
