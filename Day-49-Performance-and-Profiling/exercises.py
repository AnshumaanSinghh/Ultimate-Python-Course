"""
Day 49 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge

About the checks: several tests use BIG inputs with a time limit of a couple
of seconds. An efficient solution finishes in milliseconds; an O(n^2) one
runs out of time and is reported as [FAIL] "too slow".
"""

import cProfile
import pstats
import time
from collections import deque
from functools import lru_cache


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Time a function
# -----------------------------------------------------------------------------
def time_function(func, *args):
    """Call func(*args) and return a tuple (result, seconds_taken), measuring
    with time.perf_counter().

    >>> result, seconds = time_function(sum, [1, 2, 3])
    >>> result
    6
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Fast common elements with a set
# -----------------------------------------------------------------------------
def common_elements(a, b):
    """Return a SORTED list of the distinct values that appear in BOTH lists.
    Must handle lists of 20,000+ items quickly (hint: sets).

    >>> common_elements([3, 1, 2, 2], [2, 3, 4])
    [2, 3]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Build a CSV line with join
# -----------------------------------------------------------------------------
def csv_line(values):
    """Turn a list of values (any types) into one comma-separated string,
    using str.join (not += in a loop).

    >>> csv_line(["Ana", 31, 4.5, True])
    'Ana,31,4.5,True'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Keep only the last n items with deque
# -----------------------------------------------------------------------------
def last_n(iterable, n):
    """Return a list of the last `n` items of `iterable`, in order.
    The iterable may be HUGE, so don't store everything - a
    collections.deque with maxlen=n keeps only the newest n items.

    >>> last_n(range(10), 3)
    [7, 8, 9]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Memoise an expensive function
# -----------------------------------------------------------------------------
def count_paths(rows, cols):
    """Count the paths from the top-left to the bottom-right cell of a
    rows x cols grid, moving only RIGHT or DOWN.

    Recursive idea: a 1-row or 1-column grid has exactly 1 path; otherwise
    count_paths(r, c) = count_paths(r - 1, c) + count_paths(r, c - 1).
    Plain recursion is far too slow for a 16 x 16 grid - cache the results
    (functools.lru_cache, or a dict).

    >>> count_paths(3, 3)
    6
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Sum without building a list
# -----------------------------------------------------------------------------
def sum_of_squares(n):
    """Return 0*0 + 1*1 + ... + (n-1)*(n-1) WITHOUT building a list of all
    the squares (the test measures memory!). Hint: a generator expression.

    >>> sum_of_squares(4)      # 0 + 1 + 4 + 9
    14
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Find the first duplicate in O(n)
# -----------------------------------------------------------------------------
def first_duplicate(items):
    """Return the first item that appears for the SECOND time while scanning
    from left to right, or None if all items are unique. Must be O(n).

    >>> first_duplicate([3, 1, 4, 1, 5, 3])
    1
    >>> first_duplicate([1, 2, 3]) is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Profile and report the hot spot
# -----------------------------------------------------------------------------
def find_hot_spot(func):
    """Run func() under cProfile and return the NAME (a str) of the Python
    function with the largest tottime (time spent inside the function
    itself). Ignore built-in functions: in pstats.Stats(profiler).stats their
    key's filename is "~".

    Hint: Stats(...).stats is a dict mapping
        (filename, line_number, function_name) -> (cc, ncalls, tottime, cumtime, callers)
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
import threading
import tracemalloc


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


def _within(seconds, func, *args):
    """Run func(*args) but give up after `seconds` (reports 'too slow')."""
    outcome = {}

    def target():
        try:
            outcome["value"] = func(*args)
        except Exception as error:  # hand the error back to the main thread
            outcome["error"] = error

    worker = threading.Thread(target=target, daemon=True)
    worker.start()
    worker.join(seconds)
    assert not worker.is_alive(), f"too slow - took more than {seconds} s (look for an O(n^2) step)"
    if "error" in outcome:
        raise outcome["error"]
    return outcome["value"]


def _test_ex1():
    got = time_function(sum, [1, 2, 3])
    assert isinstance(got, tuple) and len(got) == 2, "return a tuple (result, seconds)"
    assert got[0] == 6, "the first item should be the function's result"
    _, seconds = time_function(time.sleep, 0.05)
    assert isinstance(seconds, float) and seconds >= 0.04, f"time.sleep(0.05) should take ~0.05 s, measured {seconds}"


def _test_ex2():
    assert common_elements([3, 1, 2, 2], [2, 3, 4]) == [2, 3], "common_elements([3, 1, 2, 2], [2, 3, 4]) -> [2, 3]"
    assert common_elements([1], [2]) == [], "no common values -> []"
    a = list(range(0, 40_000, 2))       # 20,000 even numbers
    b = list(range(0, 40_000, 3))       # multiples of 3
    got = _within(2, common_elements, a, b)
    assert got == list(range(0, 40_000, 6)), "big lists: common values are the multiples of 6"


def _test_ex3():
    assert csv_line(["Ana", 31, 4.5, True]) == "Ana,31,4.5,True", "csv_line(['Ana', 31, 4.5, True]) -> 'Ana,31,4.5,True'"
    assert csv_line([]) == "", "an empty list gives an empty string"


def _test_ex4():
    assert last_n(range(10), 3) == [7, 8, 9], "last_n(range(10), 3) -> [7, 8, 9]"
    assert last_n([1, 2], 5) == [1, 2], "fewer items than n -> all of them"
    tracemalloc.start()
    got = _within(3, last_n, range(1_000_000), 3)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert got == [999_997, 999_998, 999_999], f"got {got}"
    assert peak < 1_000_000, f"used {peak:,} bytes - don't keep all the items (use deque(maxlen=n))"


def _test_ex5():
    assert count_paths(1, 5) == 1, "a single row has one path"
    assert count_paths(3, 3) == 6, "count_paths(3, 3) -> 6"
    got = _within(2, count_paths, 16, 16)
    assert got == 155_117_520, f"count_paths(16, 16) should be 155117520, got {got}"


def _test_ex6():
    assert sum_of_squares(4) == 14, "sum_of_squares(4) -> 14"
    n = 300_000
    tracemalloc.start()
    got = sum_of_squares(n)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert got == (n - 1) * n * (2 * n - 1) // 6, "wrong total for a large n"
    assert peak < 1_000_000, f"used {peak:,} bytes of memory - use a generator, not a list"


def _test_ex7():
    assert first_duplicate([3, 1, 4, 1, 5, 3]) == 1, "first_duplicate([3, 1, 4, 1, 5, 3]) -> 1"
    assert first_duplicate([1, 2, 3]) is None, "all unique -> None"
    assert first_duplicate(["a", "b", "a"]) == "a", "works for strings too"
    big = list(range(50_000)) + [49_999]
    assert _within(2, first_duplicate, big) == 49_999, "the duplicate in the big list is 49999"


def _fast_part():
    return sum(range(1000))


def _slow_part():
    total = 0
    for i in range(300_000):
        total += i % 7
    return total


def _pipeline():
    _fast_part()
    _slow_part()
    _fast_part()


def _test_ex8():
    got = find_hot_spot(_pipeline)
    assert got == "_slow_part", f"the hot spot is '_slow_part', got {got!r}"


if __name__ == "__main__":
    print("Day 49 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Time a function", _test_ex1),
        _check("Exercise 2 - Common elements", _test_ex2),
        _check("Exercise 3 - CSV line with join", _test_ex3),
        _check("Exercise 4 - Last n with deque", _test_ex4),
        _check("Exercise 5 - Memoised grid paths", _test_ex5),
        _check("Exercise 6 - Generator sum", _test_ex6),
        _check("Exercise 7 - First duplicate", _test_ex7),
        _check("Exercise 8 - Find the hot spot", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
