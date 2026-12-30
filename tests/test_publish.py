import contextlib
import http.server
import io
import json
import pathlib
import sys
import tempfile
import threading
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "scripts"))
import publish


class FakeLinkedIn(http.server.BaseHTTPRequestHandler):
    def reply(self, status, body=b"{}"):
        self.send_response(status)
        self.send_header("X-RestLi-Id", "urn:li:share:1")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.reply(200, b'{"sub": "abc", "name": "Test User"}')

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.posts.append((self.path, dict(self.headers), body))
        self.reply(self.server.status)

    def log_message(self, *args):
        pass


class Publish(unittest.TestCase):
    def setUp(self):
        self.server = http.server.HTTPServer(("127.0.0.1", 0), FakeLinkedIn)
        self.server.posts, self.server.status = [], 201
        threading.Thread(target=self.server.serve_forever, args=(0.01,), daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        (self.root / "drafts").mkdir()
        self.draft = self.root / "drafts" / "a.txt"
        self.draft.write_text("Hello 世界\n", encoding="utf-8")

    def run_main(self, answer="PUBLISH", tty=True, target=None):
        output = io.StringIO()
        with mock.patch("sys.stdin.isatty", return_value=tty, create=True), \
                mock.patch("builtins.input", return_value=answer), \
                mock.patch("getpass.getpass", return_value="secret-token"), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = publish.main([target or str(self.draft)], f"http://127.0.0.1:{self.server.server_port}")
        self.assertNotIn("secret-token", output.getvalue())
        self.output = output.getvalue()
        return code

    def test_publishes_exact_text_then_refuses_repeat(self):
        self.assertEqual(self.run_main(), 0)
        path, headers, body = self.server.posts[0]
        self.assertEqual(path, "/v2/ugcPosts")
        self.assertEqual(headers["Authorization"], "Bearer secret-token")
        self.assertEqual(body["author"], "urn:li:person:abc")
        share = body["specificContent"]["com.linkedin.ugc.ShareContent"]
        self.assertEqual(share["shareCommentary"]["text"], "Hello 世界")
        self.assertTrue((self.root / "published" / "a.txt").exists())
        self.draft.write_text("Hello again", encoding="utf-8")
        self.assertEqual(self.run_main(), 1)
        self.assertEqual(len(self.server.posts), 1)

    def test_nothing_sent_without_approval(self):
        for answer in ("", "yes", "publish"):
            self.assertEqual(self.run_main(answer), 1)
        self.assertEqual(self.run_main(tty=False), 1)
        self.draft.write_text("[ADD: result]", encoding="utf-8")
        self.assertEqual(self.run_main(), 1)
        self.assertEqual(self.server.posts, [])
        self.assertTrue(self.draft.exists())

    def test_read_only_mode_never_posts(self):
        self.assertEqual(self.run_main(target="--test"), 0)
        self.assertIn("Test User", self.output)
        self.assertEqual(self.run_main(target="--test", tty=False), 1)
        self.assertEqual(self.server.posts, [])

    def test_refusal_keeps_draft(self):
        self.server.status = 403
        self.assertEqual(self.run_main(), 1)
        self.assertTrue(self.draft.exists())


if __name__ == "__main__":
    unittest.main()
