"""Run from the project folder:  python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from preprocess import ngrams, preprocess, tokenize, top_words  # noqa: E402


class TestPreprocess(unittest.TestCase):
    def test_lowercase_and_punctuation(self):
        self.assertEqual(tokenize("Hello, World!"), ["hello", "world"])

    def test_urls_removed(self):
        self.assertNotIn("https", tokenize("see https://example.com now"))

    def test_contractions_kept(self):
        self.assertIn("didn't", tokenize("I didn't"))

    def test_stopwords_and_numbers(self):
        self.assertEqual(preprocess("The 2 cats are here"), ["cats", "here"])

    def test_empty(self):
        self.assertEqual(preprocess(""), [])

    def test_bigrams(self):
        self.assertEqual(ngrams(["a", "b", "c"]), [("a", "b"), ("b", "c")])

    def test_top_words(self):
        self.assertEqual(top_words(["cat cat dog"], 1), [("cat", 2)])


if __name__ == "__main__":
    unittest.main()
