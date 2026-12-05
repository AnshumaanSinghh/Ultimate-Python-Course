"""
Day 45 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import asyncio
import time


# -----------------------------------------------------------------------------
# Helpers used by the exercises (same as in exercises.py)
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


_tracker = {"active": 0, "peak": 0}


async def fake_download(url):
    """Pretend to download `url` (0.05 s) and return its length."""
    _tracker["active"] += 1
    _tracker["peak"] = max(_tracker["peak"], _tracker["active"])
    await asyncio.sleep(0.05)
    _tracker["active"] -= 1
    return len(url)


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Your first coroutine
# -----------------------------------------------------------------------------
async def greet(name, delay):
    """Wait `delay` seconds (without blocking!), then return a greeting."""
    # asyncio.sleep pauses THIS coroutine only. The event loop is free to run
    # other tasks meanwhile. time.sleep would freeze the whole loop.
    await asyncio.sleep(delay)
    return f"Hello, {name}!"


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Run coroutines concurrently with gather
# -----------------------------------------------------------------------------
async def fetch_all(names):
    """Fetch every name concurrently; results in input order."""
    # The generator expression creates one coroutine per name, and * unpacks
    # them into separate arguments: gather(fake_fetch("a"), fake_fetch("b"), ...).
    # gather runs them all at once and returns results IN ORDER.
    results = await asyncio.gather(*(fake_fetch(name) for name in names))
    return list(results)   # gather already returns a list; list() makes it explicit

    # GOTCHA: this version is SEQUENTIAL - each await finishes before the next starts:
    #     return [await fake_fetch(name) for name in names]


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Start a background task
# -----------------------------------------------------------------------------
async def fetch_while_working(name):
    """Run fake_fetch in the background while side_work runs."""
    # create_task schedules fake_fetch to start running at the next await.
    task = asyncio.create_task(fake_fetch(name))
    # While we await side_work, the event loop also runs our task - so both
    # 0.1 s waits overlap.
    side = await side_work()
    # The task has (almost) finished by now; awaiting it just collects the result.
    fetched = await task
    return side, fetched

    # PRO VERSION: for exactly two coroutines, gather is simpler:
    #     side, fetched = await asyncio.gather(side_work(), fake_fetch(name))
    # create_task shines when you want to START something now and decide
    # LATER (maybe in another function) when to await it.


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Give up after a timeout
# -----------------------------------------------------------------------------
async def fetch_with_timeout(delay, timeout):
    """Return 'done', or 'timeout' if fake_slow takes longer than `timeout`."""
    try:
        # wait_for cancels fake_slow if it runs past `timeout` and raises
        # asyncio.TimeoutError (the built-in TimeoutError on 3.11+).
        return await asyncio.wait_for(fake_slow(delay), timeout=timeout)
    except asyncio.TimeoutError:
        return "timeout"

    # PRO VERSION (Python 3.11+): a timeout around a whole block:
    #     try:
    #         async with asyncio.timeout(timeout):
    #             return await fake_slow(delay)
    #     except TimeoutError:
    #         return "timeout"


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - An async generator
# -----------------------------------------------------------------------------
async def countdown(n, delay=0.01):
    """Yield n, n-1, ..., 1, waiting `delay` seconds before each value."""
    # "async def" + "yield" = an ASYNC GENERATOR. It can await between yields,
    # which a normal generator can't.
    for value in range(n, 0, -1):
        await asyncio.sleep(delay)
        yield value


async def collect_countdown(n):
    """Collect countdown(n) into a list with an async comprehension."""
    # "async for" inside a comprehension = an async comprehension.
    # It's only allowed inside an async def function.
    return [value async for value in countdown(n)]


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Polite crawler with a Semaphore
# -----------------------------------------------------------------------------
async def crawl(urls, max_concurrent):
    """Download all urls concurrently, at most max_concurrent at a time."""
    # Create the Semaphore INSIDE the coroutine, so it belongs to the event
    # loop that asyncio.run() created for this call.
    limit = asyncio.Semaphore(max_concurrent)

    async def download_politely(url):
        async with limit:        # waits here while max_concurrent are inside
            return await fake_download(url)

    # gather still starts ALL the coroutines at once - the semaphore is what
    # holds the extra ones back until a slot frees up.
    return list(await asyncio.gather(*(download_politely(url) for url in urls)))

    # PRO TIP: for huge url lists, creating one coroutine per url is fine
    #          (they're cheap), but for millions consider a fixed number of
    #          worker tasks pulling urls from an asyncio.Queue instead.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Retry with exponential backoff
# -----------------------------------------------------------------------------
async def retry(make_coro, attempts=3, base_delay=0.01):
    """Await make_coro(), retrying with exponential backoff on failure."""
    for attempt in range(attempts):
        try:
            # Call make_coro() EACH time - a coroutine object can only be
            # awaited once, so we need a fresh one per attempt.
            return await make_coro()
        except Exception:
            if attempt == attempts - 1:
                raise            # out of attempts: re-raise the LAST exception
            # Backoff: 1x, 2x, 4x, 8x... the base delay.
            await asyncio.sleep(base_delay * 2 ** attempt)

    # GOTCHA: catching bare `Exception` is fine here, but never catch
    #         BaseException - that would swallow asyncio.CancelledError (a
    #         BaseException since 3.8) and break timeouts and cancellation.
    # PRO VERSION: production retry logic adds JITTER (a random extra delay,
    #         e.g. random.uniform(0, delay)) so thousands of clients don't all
    #         retry at the same instant, retries only errors that are worth
    #         retrying (timeouts, 503s - not 404s), and caps the maximum delay.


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
    print("Day 45 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
