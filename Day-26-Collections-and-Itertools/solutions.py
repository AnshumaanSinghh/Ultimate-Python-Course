"""
Day 26 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import itertools
import math
from collections import Counter, defaultdict, deque, namedtuple


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Top words with Counter
# -----------------------------------------------------------------------------
def top_words(text, n):
    """Return the n most common words as (word, count) tuples."""
    # lower() so "THE" and "the" count as the same word;
    # split() with no argument splits on any run of whitespace.
    counts = Counter(text.lower().split())
    # most_common(n) returns the n highest counts, biggest first.
    return counts.most_common(n)

# PRO VERSION: strip punctuation too, so "cat," and "cat" match:
#     import re
#     Counter(re.findall(r"[a-z']+", text.lower())).most_common(n)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Group words by length with defaultdict
# -----------------------------------------------------------------------------
def group_by_length(words):
    """Map each word length to the words with that length."""
    groups = defaultdict(list)          # a missing key starts as []
    for word in words:
        groups[len(word)].append(word)  # no "if key not in groups" needed
    return dict(groups)                 # hand back a plain dict

# NOTE: returning dict(groups) is a good habit - callers won't accidentally
#       create keys just by looking them up.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - A Point namedtuple and distance
# -----------------------------------------------------------------------------
Point = namedtuple("Point", ["x", "y"])


def distance(p, q):
    """Return the straight-line distance between two Points."""
    # Pythagoras: sqrt(dx^2 + dy^2). math.hypot does exactly that, and
    # handles very large/small numbers more accurately than doing it by hand.
    return math.hypot(q.x - p.x, q.y - p.y)

# PRO VERSION: Points ARE tuples, so math.dist works directly:
#     return math.dist(p, q)
# PRO TIP: typing.NamedTuple gives the same thing with type hints (Day 39):
#     class Point(NamedTuple):
#         x: float
#         y: float


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Last N lines with deque
# -----------------------------------------------------------------------------
def last_lines(lines, n):
    """Return the last n items of any iterable."""
    # A deque with maxlen=n throws away old items as new ones arrive, so it
    # only ever holds n items in memory - even for a huge file.
    return list(deque(lines, maxlen=n))

# NOTE: deque(iterable, maxlen) consumes the whole iterable, keeping the tail.
# PRO TIP: this is literally how `tail -n` can work on a 10 GB log file
#          without loading the file into memory.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Moving average
# -----------------------------------------------------------------------------
def moving_average(values, window):
    """Average every full window of consecutive values (2 decimals)."""
    result = []
    current = deque(maxlen=window)   # holds the most recent `window` values
    for value in values:
        current.append(value)        # the oldest value drops off automatically
        if len(current) == window:   # only full windows count
            result.append(round(sum(current) / window, 2))
    return result

# PRO VERSION: keep a running total so each step is O(1) instead of O(window):
#     total, buf, out = 0, deque(), []
#     for v in values:
#         buf.append(v); total += v
#         if len(buf) > window: total -= buf.popleft()
#         if len(buf) == window: out.append(round(total / window, 2))
#     return out


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Run-length encoding with groupby
# -----------------------------------------------------------------------------
def run_length_encode(text):
    """Compress runs of repeated characters as <char><count>."""
    parts = []
    # groupby yields (character, group-iterator) for each CONSECUTIVE run.
    for char, run in itertools.groupby(text):
        count = sum(1 for _ in run)     # count without building a list
        parts.append(f"{char}{count}")
    return "".join(parts)

# PRO VERSION: as a single expression:
#     return "".join(f"{c}{len(list(g))}" for c, g in itertools.groupby(text))
# NOTE: here groupby's "consecutive only" behaviour is exactly what we WANT -
#       "aabaa" must become a2b1a2, not a4b1.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Chunk any iterable with islice
# -----------------------------------------------------------------------------
def chunked(iterable, size):
    """Split any iterable into lists of `size` items."""
    if size < 1:
        raise ValueError("size must be at least 1")
    iterator = iter(iterable)        # ONE shared iterator, so each islice continues where the last stopped
    chunks = []
    while True:
        chunk = list(itertools.islice(iterator, size))   # take up to `size` items
        if not chunk:                # nothing left -> done
            break
        chunks.append(chunk)
    return chunks

# GOTCHA: calling islice(iterable, size) on a LIST repeatedly would restart
#         from the beginning every time. iter() first is the key trick.
# PRO VERSION (3.12+ only): [list(c) for c in itertools.batched(iterable, size)]


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Anagram groups
# -----------------------------------------------------------------------------
def anagram_groups(words):
    """Group anagrams (ignoring case); return sorted groups of 2+ words."""
    groups = defaultdict(list)
    for word in words:
        # Anagrams have the same letters, so sorting the letters gives every
        # anagram the SAME key: "listen" and "silent" -> "eilnst".
        key = "".join(sorted(word.lower()))
        groups[key].append(word)
    return sorted(sorted(group) for group in groups.values() if len(group) >= 2)

# PRO TIP: sorting each word costs O(k log k) for a word of length k. For very
#          long words, a letter-count key is O(k):
#     key = frozenset(Counter(word.lower()).items())
#     (frozenset because dict keys must be hashable - Day 12.)


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 26 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
