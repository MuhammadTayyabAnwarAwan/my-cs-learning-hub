"""Run from the project folder:  python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import main  # noqa: E402


class TestBasics(unittest.TestCase):
    def setUp(self):
        self.img = np.zeros((100, 200, 3), dtype=np.uint8)

    def test_resize_keeps_aspect_ratio(self):
        self.assertEqual(main.resize(self.img, 100).shape, (50, 100, 3))

    def test_gray_has_one_channel(self):
        self.assertEqual(main.to_gray(self.img).shape, (100, 200))

    def test_rotate_swaps_dimensions(self):
        self.assertEqual(main.rotate(self.img, 90).shape, (200, 100, 3))

    def test_bad_angle(self):
        with self.assertRaises(ValueError):
            main.rotate(self.img, 45)

    def test_missing_file_returns_error_code(self):
        self.assertEqual(main.main(["--input", "does-not-exist.jpg", "--op", "info"]), 1)


if __name__ == "__main__":
    unittest.main()
