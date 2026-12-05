"""
Day 49 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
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
    """Return (func(*args), seconds_taken)."""
    start = time.perf_counter()          # high-resolution, never jumps backwards
    result = func(*args)
    return result, time.perf_counter() - start
    # PRO VERSION: as a decorator (Day 28) or a context manager (Day 29) you can
    #              time any block. For tiny snippets use timeit, which repeats
    #              the code many times to smooth out noise.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Fast common elements with a set
# -----------------------------------------------------------------------------
def common_elements(a, b):
    """Sorted distinct values present in both lists - O(n log n)."""
    # Building each set is O(n); the intersection is O(min(len)); sorting the
    # result is O(k log k). The slow version - [x for x in a if x in b] -
    # scans list b for EVERY x: O(n * m).
    return sorted(set(a) & set(b))
    # NOTE: & on two sets means "intersection" (Day 12).


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Build a CSV line with join
# -----------------------------------------------------------------------------
def csv_line(values):
    """Join values with commas using str.join."""
    # join needs STRINGS, so convert each value with str() first.
    return ",".join(str(value) for value in values)
    # GOTCHA: real CSV needs quoting for values that contain commas, quotes or
    #         newlines ("Smith, John"). For real files use the csv module (Day 23).


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Keep only the last n items with deque
# -----------------------------------------------------------------------------
def last_n(iterable, n):
    """Return the last n items using a bounded deque."""
    # A deque with maxlen automatically drops the OLDEST item when a new one
    # arrives, so memory stays O(n) however long the iterable is.
    return list(deque(iterable, maxlen=n))
    # NOTE: list(iterable)[-n:] gives the same answer but stores EVERYTHING
    #       first - impossible for a 50 GB log file. (It's also wrong for
    #       n=0: [-0:] means the whole list!)
    # PRO TIP: this is exactly how the Unix "tail" command can be written.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Memoise an expensive function
# -----------------------------------------------------------------------------
@lru_cache(maxsize=None)
def count_paths(rows, cols):
    """Count right/down paths through a rows x cols grid (memoised)."""
    if rows == 1 or cols == 1:
        return 1
    # Without the cache, the same (r, c) pairs are recomputed an exponential
    # number of times. With it, each of the rows * cols pairs is computed ONCE.
    return count_paths(rows - 1, cols) + count_paths(rows, cols - 1)

    # PRO VERSION: there's a closed formula - choose which (rows - 1) of the
    # (rows + cols - 2) moves go DOWN:
    #     import math
    #     return math.comb(rows + cols - 2, rows - 1)
    # Always look for the maths before optimising the code!


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Sum without building a list
# -----------------------------------------------------------------------------
def sum_of_squares(n):
    """Sum of squares below n, using O(1) memory."""
    # The generator expression (no square brackets!) produces one square at a
    # time and sum() consumes it immediately - nothing is stored.
    return sum(i * i for i in range(n))
    # GOTCHA: sum([i * i for i in range(n)]) builds the full list first -
    #         for n = 300,000 that's several MB of memory for no reason.
    # PRO VERSION: (n - 1) * n * (2 * n - 1) // 6 is O(1) time as well.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Find the first duplicate in O(n)
# -----------------------------------------------------------------------------
def first_duplicate(items):
    """Return the first item seen twice (scanning left to right), else None."""
    seen = set()
    for item in items:
        if item in seen:     # O(1) average lookup...
            return item
        seen.add(item)       # ...and O(1) average insert -> O(n) overall
    return None
    # GOTCHA: items.count(x) > 1 or "x in items[:i]" inside the loop is O(n^2).
    # NOTE: this needs hashable items. For unhashable ones (lists), you'd
    #       convert each to a tuple first.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Profile and report the hot spot
# -----------------------------------------------------------------------------
def find_hot_spot(func):
    """Profile func() and return the name of the slowest Python function."""
    profiler = cProfile.Profile()
    profiler.enable()
    try:
        func()
    finally:
        profiler.disable()        # stop profiling even if func() crashes

    stats = pstats.Stats(profiler).stats
    # Each key is (filename, line, name); each value is
    # (primitive calls, total calls, tottime, cumtime, callers).
    python_functions = {key: value for key, value in stats.items() if key[0] != "~"}
    hottest = max(python_functions, key=lambda key: python_functions[key][2])
    return hottest[2]

    # PRO TIP: Python 3.8+ lets you write `with cProfile.Profile() as profiler:`
    #          instead of enable()/disable().
    # PRO VERSION: for a human-readable report:
    #     pstats.Stats(profiler).strip_dirs().sort_stats("tottime").print_stats(5)


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 49 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
