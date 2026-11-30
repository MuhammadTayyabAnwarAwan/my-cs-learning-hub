"""Run from the project folder:  python -m unittest discover tests  (no Ollama needed)"""
import json
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import chat  # noqa: E402


class FakeResponse:
    def __init__(self, body):
        self.body = json.dumps(body).encode()

    def read(self):
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


class TestChat(unittest.TestCase):
    def test_payload(self):
        p = chat.build_payload("m", [{"role": "user", "content": "hi"}], 0.2)
        self.assertEqual(p["options"]["temperature"], 0.2)
        self.assertFalse(p["stream"])

    def test_ask_parses_answer(self):
        body = {"message": {"content": "hello"}, "eval_count": 3}
        with mock.patch("urllib.request.urlopen", return_value=FakeResponse(body)):
            answer, stats = chat.ask("http://x", {})
        self.assertEqual(answer, "hello")
        self.assertEqual(stats["eval_count"], 3)

    def test_quit(self):
        with mock.patch("builtins.input", side_effect=["/quit"]):
            self.assertEqual(chat.main([]), 0)


if __name__ == "__main__":
    unittest.main()
