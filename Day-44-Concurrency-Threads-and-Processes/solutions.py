"""
Day 44 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import math
import queue
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Run a function in a thread
# -----------------------------------------------------------------------------
def run_in_thread(func, *args):
    """Run func(*args) in a NEW thread, wait for it, and return its result."""
    result = []   # a mutable box the thread can put its answer into

    def target():
        # This inner function runs in the new thread. It can see `result`
        # (a closure - Day 16) and append to it.
        result.append(func(*args))

    worker = threading.Thread(target=target)
    worker.start()   # run target() in the background...
    worker.join()    # ...and wait for it to finish before reading `result`
    return result[0]

    # PRO VERSION: let an executor manage the thread AND the return value
    # (it also re-raises exceptions from the thread, which this version loses):
    #     with ThreadPoolExecutor(max_workers=1) as pool:
    #         return pool.submit(func, *args).result()


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Start and join many threads
# -----------------------------------------------------------------------------
def parallel_sleep(n, delay):
    """Start n sleeping threads, join them all, return the elapsed seconds."""
    start = time.perf_counter()
    threads = [threading.Thread(target=time.sleep, args=(delay,)) for _ in range(n)]
    # Start ALL threads first, THEN join them all. If you joined each thread
    # right after starting it, they'd run one at a time (n * delay seconds).
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return time.perf_counter() - start


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Fix the race condition with a lock
# -----------------------------------------------------------------------------
class SafeCounter:
    """A counter that many threads can increment at once."""

    def __init__(self):
        self.value = 0
        self._lock = threading.Lock()   # one lock per counter object

    def increment(self):
        # Only one thread at a time may run the read-modify-write below, so no
        # thread can read a value that another thread is about to overwrite.
        with self._lock:
            current = self.value
            time.sleep(0)
            self.value = current + 1

    # PRO TIP: keep the code inside a lock as SHORT as possible - every other
    #          thread waits while you hold it. Never do slow I/O while locked.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Thread pool map
# -----------------------------------------------------------------------------
def fake_fetch(url):
    """Pretend to download `url` (waits 0.1 s) and return its length."""
    time.sleep(0.1)
    return len(url)


def fetch_all(urls):
    """Fetch every url concurrently and return results in input order."""
    if not urls:
        return []    # ThreadPoolExecutor(max_workers=0) would raise ValueError
    # pool.map returns results in the SAME ORDER as the inputs, even if the
    # calls finish in a different order. The `with` block waits for them all.
    with ThreadPoolExecutor(max_workers=len(urls)) as pool:
        return list(pool.map(fake_fetch, urls))

    # PRO TIP: in real code, cap the workers (e.g. max_workers=min(32, len(urls)))
    #          so 10,000 urls don't create 10,000 threads and hammer the server.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Producer / consumer queue
# -----------------------------------------------------------------------------
def square_with_workers(numbers, num_workers):
    """Square every number with consumer threads; return a sorted list."""
    jobs = queue.Queue()
    results = queue.Queue()     # Queue is thread-safe, so no extra lock needed

    def worker():
        while True:
            number = jobs.get()          # blocks until something is available
            if number is None:           # the sentinel: time to stop
                break
            results.put(number * number)

    threads = [threading.Thread(target=worker) for _ in range(num_workers)]
    for t in threads:
        t.start()

    for number in numbers:               # producer: hand out the work
        jobs.put(number)
    for _ in threads:                    # one sentinel PER worker, so each stops
        jobs.put(None)

    for t in threads:
        t.join()

    squares = []
    while not results.empty():           # safe now: every worker has finished
        squares.append(results.get())
    return sorted(squares)

    # GOTCHA: if you sent only ONE None for several workers, the others would
    #         wait on jobs.get() forever and join() would never return.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - First result wins
# -----------------------------------------------------------------------------
def slow_task(delay):
    """Sleep for `delay` seconds, then return delay."""
    time.sleep(delay)
    return delay


def first_to_finish(delays):
    """Return the result of whichever slow_task finishes first."""
    with ThreadPoolExecutor(max_workers=len(delays)) as pool:
        futures = [pool.submit(slow_task, d) for d in delays]
        # as_completed yields each future the moment it's done, so the first
        # one it gives us is the fastest task.
        for future in as_completed(futures):
            return future.result()
    # NOTE: returning inside the `with` block still waits for the slower tasks
    #       to finish when the pool shuts down - threads can't be killed.

    # PRO VERSION: concurrent.futures.wait(futures, return_when=FIRST_COMPLETED)
    #              returns (done, not_done) sets; you can also call
    #              pool.shutdown(wait=False, cancel_futures=True) (3.9+) to drop
    #              tasks that haven't STARTED yet.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Parallel prime counting with processes
# -----------------------------------------------------------------------------
def count_primes_in_range(start, stop):
    """Return how many primes n satisfy start <= n < stop."""
    count = 0
    for n in range(max(start, 2), stop):          # 0 and 1 are not prime
        # math.isqrt(n) is the integer square root - no floating-point errors.
        if all(n % d for d in range(2, math.isqrt(n) + 1)):
            count += 1
    return count


def count_primes_parallel(limit, workers=4):
    """Count the primes below `limit` using a ProcessPoolExecutor."""
    chunk = math.ceil(limit / workers)            # round UP so nothing is missed
    starts = list(range(0, limit, chunk))
    # min() stops the last chunk from running past `limit`.
    stops = [min(s + chunk, limit) for s in starts]

    # count_primes_in_range is a TOP-LEVEL function, so it can be pickled and
    # sent to the worker processes. map() with two iterables calls
    # count_primes_in_range(starts[0], stops[0]), (starts[1], stops[1]), ...
    with ProcessPoolExecutor(max_workers=workers) as pool:
        return sum(pool.map(count_primes_in_range, starts, stops))

    # PRO TIP: equal-SIZED chunks aren't equal WORK here - big numbers take
    #          longer to test, so the last chunk finishes last. Splitting into
    #          many small chunks (more chunks than workers) balances the load.
    # PRO VERSION: a Sieve of Eratosthenes counts primes below 20,000 in a
    #          millisecond in ONE process - always check whether a better
    #          algorithm beats parallelism before reaching for processes!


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
    print("Day 44 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
