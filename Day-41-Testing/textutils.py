"""
textutils.py - small text helpers whose DOCSTRINGS double as tests (doctest).

Every ">>>" line below is run as Python, and its output must match the line
underneath exactly. Run the doctests directly with:

    python -m doctest textutils.py -v

test_textutils.py also adds them to the normal unittest run.
"""

import re


def slugify(text: str) -> str:
    """Turn a title into a URL-friendly "slug".

    >>> slugify("Hello, World!")
    'hello-world'
    >>> slugify("  Python   3.12 is OUT  ")
    'python-3-12-is-out'
    >>> slugify("")
    ''
    """
    words = re.findall(r"[a-z0-9]+", text.lower())
    return "-".join(words)


def is_palindrome(text: str) -> bool:
    """True if `text` reads the same backwards, ignoring case, spaces and punctuation.

    >>> is_palindrome("Racecar")
    True
    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    >>> is_palindrome("Python")
    False
    """
    letters = [char for char in text.lower() if char.isalnum()]
    return letters == letters[::-1]


def word_count(text: str) -> dict[str, int]:
    """Count words (case-insensitive).

    >>> word_count("the cat and THE hat")
    {'the': 2, 'cat': 1, 'and': 1, 'hat': 1}
    """
    counts: dict[str, int] = {}
    for word in re.findall(r"[a-z']+", text.lower()):
        counts[word] = counts.get(word, 0) + 1
    return counts
