"""toolkit.text - small string helpers."""

__all__ = ["slugify", "word_count"]


def _normalise_spaces(text):
    """Private helper: collapse runs of whitespace into single spaces."""
    return " ".join(text.split())


def slugify(text):
    """Turn a title into a URL-friendly 'slug'.

    >>> slugify("  Hello, World! Python 101 ")
    'hello-world-python-101'
    """
    kept = "".join(ch.lower() if ch.isalnum() else " " for ch in text)
    return _normalise_spaces(kept).replace(" ", "-")


def word_count(text):
    """Return the number of words in text."""
    return len(text.split())
