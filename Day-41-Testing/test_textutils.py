"""
test_textutils.py - unittest tests for textutils.py, PLUS its doctests.

The load_tests() function at the bottom is part of unittest's "load_tests
protocol": when unittest discovers this file, it calls load_tests(), which
lets us add the doctests from textutils.py to the same run.
"""

import doctest
import unittest

import textutils
from textutils import is_palindrome, slugify, word_count


class TestSlugify(unittest.TestCase):
    def test_simple_title(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_collapses_spaces_and_symbols(self):
        self.assertEqual(slugify("  A -- B  "), "a-b")

    def test_already_a_slug_is_unchanged(self):
        self.assertEqual(slugify("already-a-slug"), "already-a-slug")


class TestIsPalindrome(unittest.TestCase):
    def test_true_cases(self):
        for text in ("level", "Never odd or even", "12321", ""):
            with self.subTest(text=text):
                self.assertTrue(is_palindrome(text))

    def test_false_cases(self):
        for text in ("python", "ab"):
            with self.subTest(text=text):
                self.assertFalse(is_palindrome(text))


class TestWordCount(unittest.TestCase):
    def test_counts_case_insensitively(self):
        self.assertEqual(word_count("Go go GO"), {"go": 3})

    def test_empty_text(self):
        self.assertEqual(word_count(""), {})

    def test_keys_are_words(self):
        # assertIn / assertNotIn check membership.
        counts = word_count("don't stop")
        self.assertIn("don't", counts)
        self.assertNotIn("", counts)


def load_tests(loader, tests, ignore):
    """Add textutils' doctests to this module's tests (unittest calls this)."""
    tests.addTests(doctest.DocTestSuite(textutils))
    return tests


if __name__ == "__main__":
    unittest.main()
