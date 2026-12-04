"""Verificações HTTP do laboratório local, sem serviços de terceiros."""

import http.client
import threading
import unittest
from http.server import ThreadingHTTPServer

from server import LabHandler


class LaboratoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), LabHandler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join(timeout=3)

    def request(self, method, path, body=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            connection.request(method, path, body=body)
            response = connection.getresponse()
            return response.status, dict(response.getheaders()), response.read()
        finally:
            connection.close()

    def test_page_identifies_training_without_login(self):
        status, headers, body = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn("SIMULAÇÃO EDUCATIVA".encode(), body)
        self.assertNotIn(b'type="password"', body)
        self.assertNotIn(b"<form", body)
        self.assertIn("text/html", headers["Content-Type"])

    def test_browser_assets_available(self):
        for path, mime in [("/styles.css", "text/css"), ("/app.js", "text/javascript")]:
            with self.subTest(path=path):
                status, headers, body = self.request("GET", path)
                self.assertEqual(status, 200)
                self.assertIn(mime, headers["Content-Type"])
                self.assertGreater(len(body), 100)

    def test_submission_refused(self):
        status, _, body = self.request("POST", "/", b"exemplo-ficticio=teste")
        self.assertEqual(status, 405)
        self.assertNotIn(b"exemplo-ficticio", body)

    def test_files_outside_site_not_served(self):
        for path in ["/README.md", "/../server.py", "/%2e%2e/server.py", "/.env"]:
            with self.subTest(path=path):
                self.assertEqual(self.request("GET", path)[0], 404)

    def test_browser_policy_blocks_submission_and_network_calls(self):
        _, headers, _ = self.request("GET", "/")
        self.assertIn("connect-src 'none'", headers["Content-Security-Policy"])
        self.assertIn("form-action 'none'", headers["Content-Security-Policy"])
        self.assertEqual(headers["Cache-Control"], "no-store")
        self.assertEqual(headers["Referrer-Policy"], "no-referrer")

    def test_query_not_reflected(self):
        _, _, normal = self.request("GET", "/")
        status, _, with_query = self.request("GET", "/?exemplo=marcador-ficticio")
        self.assertEqual(status, 200)
        self.assertEqual(normal, with_query)


if __name__ == "__main__":
    unittest.main()
