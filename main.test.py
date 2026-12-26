"""Tests for the houseplant excuse entry."""

import pathlib
import unittest

from main import SENTENCE


class HouseplantExcuseTests(unittest.TestCase):
    def test_length_in_range(self) -> None:
        self.assertGreaterEqual(len(SENTENCE), 110)
        self.assertLessEqual(len(SENTENCE), 150)
        self.assertGreaterEqual(len(SENTENCE), 1)
        self.assertLessEqual(len(SENTENCE), 200)

    def test_one_sentence(self) -> None:
        self.assertTrue(SENTENCE.endswith("."))
        self.assertEqual(SENTENCE.count("."), 1)
        self.assertNotIn("\n", SENTENCE)

    def test_no_links(self) -> None:
        lowered = SENTENCE.lower()
        self.assertNotIn("http", lowered)
        self.assertNotIn("www.", lowered)

    def test_writes_only_to_output_entry(self) -> None:
        source = pathlib.Path(__file__).with_name("main.py").read_text(
            encoding="utf-8"
        )
        self.assertIn("/output/entry.txt", source)
        self.assertNotIn("__file__", source)


if __name__ == "__main__":
    unittest.main()
