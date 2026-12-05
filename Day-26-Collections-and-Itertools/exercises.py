"""
Day 26 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Try to use the tool named in each exercise - that's the point of today!

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import itertools
import math
from collections import Counter, defaultdict, deque, namedtuple


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Top words with Counter
# -----------------------------------------------------------------------------
def top_words(text, n):
    """Return the `n` most common words as a list of (word, count) tuples.
    Words are separated by whitespace and compared in lowercase.

    >>> top_words("the cat and THE hat and the bat", 2)
    [('the', 3), ('and', 2)]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Group words by length with defaultdict
# -----------------------------------------------------------------------------
def group_by_length(words):
    """Return a dict mapping each word length to the list of words with that
    length, keeping the original order inside each list.

    >>> group_by_length(["hi", "cat", "yo", "dog"])
    {2: ['hi', 'yo'], 3: ['cat', 'dog']}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - A Point namedtuple and distance
# -----------------------------------------------------------------------------
# Replace None with a namedtuple type called "Point" that has fields x and y.
Point = None  # TODO: create the namedtuple here


def distance(p, q):
    """Return the straight-line distance between two Points.

    >>> distance(Point(0, 0), Point(3, 4))
    5.0
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Last N lines with deque
# -----------------------------------------------------------------------------
def last_lines(lines, n):
    """Return a list of the last `n` items of the iterable `lines`
    (like the Unix `tail` command). Must work with ANY iterable, even one
    you can only loop over once - so don't use len() or slicing on it.

    >>> last_lines(["a", "b", "c", "d"], 2)
    ['c', 'd']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Moving average
# -----------------------------------------------------------------------------
def moving_average(values, window):
    """Return the average of every full window of `window` consecutive values,
    rounded to 2 decimal places.

    >>> moving_average([1, 2, 3, 4, 5], 3)
    [2.0, 3.0, 4.0]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Run-length encoding with groupby
# -----------------------------------------------------------------------------
def run_length_encode(text):
    """Compress runs of repeated characters as <char><count>.

    >>> run_length_encode("aaabccdddd")
    'a3b1c2d4'
    >>> run_length_encode("")
    ''
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Chunk any iterable with islice
# -----------------------------------------------------------------------------
def chunked(iterable, size):
    """Split any iterable into lists of `size` items (the last list may be
    shorter). Must work on iterators/generators, so don't use len() or
    slicing on the input. Raise ValueError if size < 1.

    >>> chunked(range(7), 3)
    [[0, 1, 2], [3, 4, 5], [6]]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Anagram groups
# -----------------------------------------------------------------------------
def anagram_groups(words):
    """Group words that are anagrams of each other (ignoring case).
    Return only groups with 2 or more words. Each group is sorted
    alphabetically, and the list of groups is sorted too.

    >>> anagram_groups(["listen", "silent", "enlist", "google", "cat", "act", "dog"])
    [['act', 'cat'], ['enlist', 'listen', 'silent']]
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
def _check(label, test):
    """Run one test function and print PASS/FAIL without crashing."""
    try:
        test()
    except AssertionError as error:
        print(f"  [FAIL] {label} -> {error}")
        return False
    except Exception as error:  # a bug in the exercise code
        print(f"  [FAIL] {label} -> {type(error).__name__}: {error}")
        return False
    print(f"  [PASS] {label}")
    return True


def _test_ex1():
    result = top_words("the cat and THE hat and the bat", 2)
    assert result == [("the", 3), ("and", 2)], f"expected [('the', 3), ('and', 2)], got {result!r}"
    assert top_words("Hi hi HI", 5) == [("hi", 3)], "case should be ignored"


def _test_ex2():
    result = group_by_length(["hi", "cat", "yo", "dog", "a"])
    assert result == {2: ["hi", "yo"], 3: ["cat", "dog"], 1: ["a"]}, f"got {result!r}"
    assert group_by_length([]) == {}, "empty input should give {}"


def _test_ex3():
    assert Point is not None, "create Point with namedtuple('Point', ['x', 'y'])"
    p = Point(3, 4)
    assert (p.x, p.y) == (3, 4), "Point needs fields x and y"
    assert isinstance(p, tuple), "Point should be a namedtuple (a kind of tuple)"
    assert distance(Point(0, 0), Point(3, 4)) == 5.0, "distance (0,0)->(3,4) is 5.0"
    assert math.isclose(distance(Point(1, 1), Point(4, 5)), 5.0), "distance (1,1)->(4,5) is 5.0"


def _test_ex4():
    assert last_lines(["a", "b", "c", "d"], 2) == ["c", "d"], "expected ['c', 'd']"
    assert last_lines(iter(range(1000)), 3) == [997, 998, 999], "should work on an iterator"
    assert last_lines(["x"], 5) == ["x"], "fewer items than n -> all of them"


def _test_ex5():
    assert moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0], "expected [2.0, 3.0, 4.0]"
    assert moving_average([10, 20], 3) == [], "no full window -> []"
    assert moving_average([1, 2, 2, 5], 2) == [1.5, 2.0, 3.5], "expected [1.5, 2.0, 3.5]"
    assert moving_average([1, 1, 2], 3) == [1.33], "averages are rounded to 2 decimals"


def _test_ex6():
    assert run_length_encode("aaabccdddd") == "a3b1c2d4", f"got {run_length_encode('aaabccdddd')!r}"
    assert run_length_encode("") == "", "empty text -> ''"
    assert run_length_encode("aabaa") == "a2b1a2", "separate runs are encoded separately"


def _test_ex7():
    assert chunked(range(7), 3) == [[0, 1, 2], [3, 4, 5], [6]], "expected [[0, 1, 2], [3, 4, 5], [6]]"
    assert chunked((x * x for x in range(4)), 2) == [[0, 1], [4, 9]], "should work on a generator"
    assert chunked([], 3) == [], "empty input -> []"
    try:
        chunked([1, 2], 0)
    except ValueError:
        pass
    else:
        raise AssertionError("size < 1 should raise ValueError")


def _test_ex8():
    words = ["listen", "silent", "enlist", "google", "cat", "act", "dog"]
    expected = [["act", "cat"], ["enlist", "listen", "silent"]]
    assert anagram_groups(words) == expected, f"expected {expected}, got {anagram_groups(words)!r}"
    assert anagram_groups(["Tea", "eat", "ate", "tan"]) == [["Tea", "ate", "eat"]], "case should be ignored when grouping"


if __name__ == "__main__":
    print("Day 26 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Top words with Counter", _test_ex1),
        _check("Exercise 2 - Group words by length", _test_ex2),
        _check("Exercise 3 - Point namedtuple and distance", _test_ex3),
        _check("Exercise 4 - Last N lines with deque", _test_ex4),
        _check("Exercise 5 - Moving average", _test_ex5),
        _check("Exercise 6 - Run-length encoding", _test_ex6),
        _check("Exercise 7 - Chunk any iterable", _test_ex7),
        _check("Exercise 8 - Anagram groups", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
