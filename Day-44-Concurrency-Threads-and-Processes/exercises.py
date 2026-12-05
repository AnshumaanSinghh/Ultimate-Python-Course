"""
Day 44 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge

GOTCHA: Exercise 7 uses processes, so the self-check runs inside
        `if __name__ == "__main__":` and every worker function must be
        defined at the top level of this file (not inside another function).
"""

import queue
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Run a function in a thread
# -----------------------------------------------------------------------------
def run_in_thread(func, *args):
    """Run func(*args) in a NEW thread, wait for it, and return its result.

    Threads don't hand back return values by themselves, so you'll need a
    place to store the result - e.g. a list the thread appends to.

    >>> run_in_thread(lambda a, b: a + b, 2, 3)
    5
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Start and join many threads
# -----------------------------------------------------------------------------
def parallel_sleep(n, delay):
    """Start n threads that each call time.sleep(delay), wait for ALL of them,
    and return how many seconds the whole thing took (a float).

    Because the threads wait at the same time, parallel_sleep(5, 0.1) should
    take about 0.1 s, not 0.5 s.
    Tip: time.perf_counter() is a precise stopwatch.
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Fix the race condition with a lock
# -----------------------------------------------------------------------------
class SafeCounter:
    """A counter that many threads can increment at once.

    increment() below has a race condition: two threads can read the same
    value and one update gets lost. Add a threading.Lock in __init__ and use
    it in increment() so the count is always correct.
    (Keep the time.sleep(0) - it makes the race easy to see.)
    """

    def __init__(self):
        self.value = 0
        # TODO: create a lock here

    def increment(self):
        # TODO: protect these three lines with the lock
        current = self.value
        time.sleep(0)
        self.value = current + 1


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Thread pool map
# -----------------------------------------------------------------------------
def fake_fetch(url):
    """Pretend to download `url` (waits 0.1 s) and return its length."""
    time.sleep(0.1)
    return len(url)


def fetch_all(urls):
    """Call fake_fetch on every url CONCURRENTLY using a ThreadPoolExecutor
    with one worker per url. Return the results as a list, in the same order
    as `urls`.

    >>> fetch_all(["a", "bb", "ccc"])
    [1, 2, 3]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Producer / consumer queue
# -----------------------------------------------------------------------------
def square_with_workers(numbers, num_workers):
    """Square every number using `num_workers` consumer threads.

    1. Put every number into a queue.Queue (the producer part).
    2. Start num_workers threads. Each takes numbers from the queue and puts
       number * number into a results queue (or a list protected by a lock).
    3. Stop the workers cleanly (e.g. send one None "sentinel" per worker).
    4. Return the squares as a SORTED list.

    >>> square_with_workers([3, 1, 2], 2)
    [1, 4, 9]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - First result wins
# -----------------------------------------------------------------------------
def slow_task(delay):
    """Sleep for `delay` seconds, then return delay."""
    time.sleep(delay)
    return delay


def first_to_finish(delays):
    """Submit slow_task(d) for every d in delays to a ThreadPoolExecutor and
    return the result of whichever task FINISHES FIRST.
    Tip: concurrent.futures.as_completed yields futures as they complete.

    >>> first_to_finish([0.3, 0.05, 0.2])
    0.05
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Parallel prime counting with processes
# -----------------------------------------------------------------------------
def count_primes_in_range(start, stop):
    """Return how many prime numbers n satisfy start <= n < stop.

    (A prime is a whole number > 1 divisible only by 1 and itself. Checking
    divisors up to the square root of n is enough.)

    >>> count_primes_in_range(0, 10)     # 2, 3, 5, 7
    4
    """
    pass  # TODO: write your code here


def count_primes_parallel(limit, workers=4):
    """Count the primes below `limit` using a ProcessPoolExecutor.

    Split range(0, limit) into `workers` chunks, count each chunk with
    count_primes_in_range in a separate process, and return the total.
    Make sure every number is counted exactly once (watch the last chunk!).

    >>> count_primes_parallel(100, workers=3)
    25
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
    assert run_in_thread(lambda a, b: a + b, 2, 3) == 5, "run_in_thread(add, 2, 3) should return 5"
    name = run_in_thread(lambda: threading.current_thread().name)
    assert name is not None, "run_in_thread should return the function's result"
    assert name != "MainThread", "the function should run in a NEW thread, not the main thread"


def _test_ex2():
    elapsed = parallel_sleep(5, 0.1)
    assert elapsed is not None, "parallel_sleep should return the elapsed seconds"
    assert elapsed >= 0.1, f"you must wait for (join) the threads - took only {elapsed:.3f} s"
    assert elapsed < 0.35, f"5 threads sleeping 0.1 s at once should take ~0.1 s, took {elapsed:.2f} s"


def _test_ex3():
    counter = SafeCounter()

    def work():
        for _ in range(300):
            counter.increment()

    threads = [threading.Thread(target=work) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert counter.value == 1200, f"4 threads x 300 increments should give 1200, got {counter.value}"


def _test_ex4():
    urls = [f"https://example.com/{'x' * i}" for i in range(8)]
    start = time.perf_counter()
    result = fetch_all(urls)
    elapsed = time.perf_counter() - start
    assert result == [len(u) for u in urls], "results should be the url lengths, in the original order"
    assert elapsed < 0.5, f"8 fetches with 8 workers should take ~0.1 s, took {elapsed:.2f} s"


def _test_ex5():
    numbers = list(range(1, 21))
    assert square_with_workers(numbers, 3) == [n * n for n in numbers], "should return the sorted squares"
    assert square_with_workers([3, 1, 2], 2) == [1, 4, 9], "square_with_workers([3, 1, 2], 2) -> [1, 4, 9]"
    assert square_with_workers([], 2) == [], "an empty list should give an empty list"


def _test_ex6():
    assert first_to_finish([0.3, 0.05, 0.2]) == 0.05, "the 0.05 s task finishes first"
    assert first_to_finish([0.01]) == 0.01, "a single task is trivially first"


def _test_ex7():
    assert count_primes_in_range(0, 10) == 4, "there are 4 primes below 10"
    assert count_primes_in_range(10, 20) == 4, "11, 13, 17, 19 -> 4 primes"
    assert count_primes_parallel(100, workers=3) == 25, "there are 25 primes below 100"
    assert count_primes_parallel(20_000, workers=4) == 2262, "there are 2262 primes below 20000"
    assert count_primes_parallel(10, workers=1) == 4, "workers=1 should still work"


if __name__ == "__main__":
    print("Day 44 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Run a function in a thread", _test_ex1),
        _check("Exercise 2 - Start and join many threads", _test_ex2),
        _check("Exercise 3 - Fix the race condition", _test_ex3),
        _check("Exercise 4 - Thread pool map", _test_ex4),
        _check("Exercise 5 - Producer / consumer queue", _test_ex5),
        _check("Exercise 6 - First result wins", _test_ex6),
        _check("Exercise 7 - Parallel prime counting", _test_ex7),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
