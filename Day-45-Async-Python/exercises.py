"""
Day 45 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge

Remember: inside async code, wait with `await asyncio.sleep(...)`,
never `time.sleep(...)`.
"""

import asyncio
import time


# -----------------------------------------------------------------------------
# Helpers used by the exercises (already written for you - don't change them)
# -----------------------------------------------------------------------------
async def fake_fetch(name):
    """Pretend to download `name` (takes 0.1 s) and return it in UPPER case."""
    await asyncio.sleep(0.1)
    return name.upper()


async def side_work():
    """Some other async job that takes 0.1 s."""
    await asyncio.sleep(0.1)
    return "side"


async def fake_slow(delay):
    """An operation that takes `delay` seconds and returns 'done'."""
    await asyncio.sleep(delay)
    return "done"


_tracker = {"active": 0, "peak": 0}   # used by fake_download to measure concurrency


async def fake_download(url):
    """Pretend to download `url` (0.05 s) and return its length.
    It records how many downloads are running at the same time."""
    _tracker["active"] += 1
    _tracker["peak"] = max(_tracker["peak"], _tracker["active"])
    await asyncio.sleep(0.05)
    _tracker["active"] -= 1
    return len(url)


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Your first coroutine
# -----------------------------------------------------------------------------
async def greet(name, delay):
    """Wait `delay` seconds (without blocking!), then return 'Hello, <name>!'.

    >>> asyncio.run(greet("Ana", 0.1))
    'Hello, Ana!'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Run coroutines concurrently with gather
# -----------------------------------------------------------------------------
async def fetch_all(names):
    """Call fake_fetch(name) for EVERY name at the same time (asyncio.gather)
    and return the results as a list in the same order as `names`.
    Five names should take about 0.1 s in total, not 0.5 s.

    >>> asyncio.run(fetch_all(["a", "b"]))
    ['A', 'B']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Start a background task
# -----------------------------------------------------------------------------
async def fetch_while_working(name):
    """Start fake_fetch(name) as a background TASK, then await side_work()
    while the fetch is running, then await the task.
    Return a tuple: (side_work_result, fetch_result).

    Both jobs take 0.1 s, so the whole thing should take about 0.1 s.

    >>> asyncio.run(fetch_while_working("report"))
    ('side', 'REPORT')
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Give up after a timeout
# -----------------------------------------------------------------------------
async def fetch_with_timeout(delay, timeout):
    """Await fake_slow(delay), but give up after `timeout` seconds.
    Return 'done' if it finished in time, or the string 'timeout' if not.

    >>> asyncio.run(fetch_with_timeout(0.01, 0.5))
    'done'
    >>> asyncio.run(fetch_with_timeout(1.0, 0.05))
    'timeout'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - An async generator
# -----------------------------------------------------------------------------
async def countdown(n, delay=0.01):
    """An ASYNC GENERATOR that yields n, n-1, ..., 1, waiting `delay` seconds
    before each value. (An async def that uses `yield`.)"""
    pass  # TODO: write your code here


async def collect_countdown(n):
    """Use an ASYNC COMPREHENSION over countdown(n) to return a list.

    >>> asyncio.run(collect_countdown(3))
    [3, 2, 1]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Polite crawler with a Semaphore
# -----------------------------------------------------------------------------
async def crawl(urls, max_concurrent):
    """Download every url with fake_download(url), concurrently, but with at
    most `max_concurrent` downloads running at the same moment
    (use asyncio.Semaphore). Return the results in the same order as `urls`.

    >>> asyncio.run(crawl(["a", "bb", "ccc"], 2))
    [1, 2, 3]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Retry with exponential backoff
# -----------------------------------------------------------------------------
async def retry(make_coro, attempts=3, base_delay=0.01):
    """Call `await make_coro()` and return its result.

    If it raises an exception, wait and try again: base_delay seconds after the
    1st failure, base_delay * 2 after the 2nd, base_delay * 4 after the 3rd...
    (exponential backoff). Try at most `attempts` times in total. If every
    attempt fails, re-raise the LAST exception.

    NOTE: make_coro is a function that RETURNS a new coroutine each time it is
    called - a coroutine object can only be awaited once.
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


def _timed(coro):
    """Run a coroutine with asyncio.run and return (result, seconds)."""
    start = time.perf_counter()
    result = asyncio.run(coro)
    return result, time.perf_counter() - start


def _test_ex1():
    result, elapsed = _timed(greet("Ana", 0.1))
    assert result == "Hello, Ana!", f"greet('Ana', 0.1) should return 'Hello, Ana!', got {result!r}"
    assert elapsed >= 0.09, "greet should wait for `delay` seconds with await asyncio.sleep(delay)"


def _test_ex2():
    names = ["a", "b", "c", "d", "e"]
    result, elapsed = _timed(fetch_all(names))
    assert result == ["A", "B", "C", "D", "E"], f"expected ['A', 'B', 'C', 'D', 'E'], got {result!r}"
    assert elapsed < 0.3, f"5 fetches with gather should take ~0.1 s, took {elapsed:.2f} s"


def _test_ex3():
    result, elapsed = _timed(fetch_while_working("report"))
    assert result == ("side", "REPORT"), f"expected ('side', 'REPORT'), got {result!r}"
    assert elapsed < 0.18, f"the task should run DURING side_work (~0.1 s total), took {elapsed:.2f} s"


def _test_ex4():
    result, _ = _timed(fetch_with_timeout(0.01, 0.5))
    assert result == "done", f"a fast operation should return 'done', got {result!r}"
    result, elapsed = _timed(fetch_with_timeout(1.0, 0.05))
    assert result == "timeout", f"a slow operation should return 'timeout', got {result!r}"
    assert elapsed < 0.5, "you should stop waiting after `timeout` seconds"


def _test_ex5():
    result, _ = _timed(collect_countdown(3))
    assert result == [3, 2, 1], f"collect_countdown(3) should return [3, 2, 1], got {result!r}"
    result, _ = _timed(collect_countdown(0))
    assert result == [], f"collect_countdown(0) should return [], got {result!r}"


def _test_ex6():
    _tracker.update(active=0, peak=0)
    urls = [f"https://site/{'p' * i}" for i in range(12)]
    result, elapsed = _timed(crawl(urls, 3))
    assert result == [len(u) for u in urls], "results should be the url lengths, in order"
    assert _tracker["peak"] <= 3, f"at most 3 downloads at once, but saw {_tracker['peak']}"
    assert _tracker["peak"] == 3, "downloads should run concurrently (up to the limit)"
    assert elapsed < 0.5, f"12 downloads, 3 at a time, should take ~0.2 s, took {elapsed:.2f} s"


def _test_ex7():
    calls = {"count": 0}

    async def flaky():
        calls["count"] += 1
        if calls["count"] < 3:
            raise ConnectionError(f"attempt {calls['count']} failed")
        return "success"

    result, elapsed = _timed(retry(flaky, attempts=3, base_delay=0.02))
    assert result == "success", f"retry should return 'success' on the 3rd attempt, got {result!r}"
    assert calls["count"] == 3, f"flaky should be called 3 times, was called {calls['count']}"
    assert elapsed >= 0.055, "wait base_delay (0.02) then base_delay * 2 (0.04) between attempts"

    async def always_fails():
        raise ValueError("nope")

    try:
        asyncio.run(retry(always_fails, attempts=2, base_delay=0.01))
    except ValueError as error:
        assert str(error) == "nope", "re-raise the original exception"
    else:
        raise AssertionError("after the last attempt, retry should re-raise the exception")


if __name__ == "__main__":
    print("Day 45 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Your first coroutine", _test_ex1),
        _check("Exercise 2 - gather", _test_ex2),
        _check("Exercise 3 - Background task", _test_ex3),
        _check("Exercise 4 - Timeout", _test_ex4),
        _check("Exercise 5 - Async generator", _test_ex5),
        _check("Exercise 6 - Semaphore crawler", _test_ex6),
        _check("Exercise 7 - Retry with backoff", _test_ex7),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
