"""
Day 45 - Async Python
=====================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

Every "network call" in this file is SIMULATED with asyncio.sleep(), so the
lesson runs offline and finishes in a couple of seconds.
"""

import asyncio
import sys
import time


def header(title):
    """Print a section divider."""
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


# =============================================================================
# 1. YOUR FIRST COROUTINE
# =============================================================================
# "async def" defines a COROUTINE FUNCTION. Calling it doesn't run the body -
# it creates a coroutine object that the event loop can run later.
async def make_tea():
    print("  Boiling water...")
    # await = "pause me here until this finishes; meanwhile run other tasks".
    # asyncio.sleep() is the async version of time.sleep(): it WAITS without
    # blocking the event loop.
    await asyncio.sleep(0.2)
    print("  Tea is ready!")
    return "tea"


async def section_1_first_coroutine():
    header("1. Your first coroutine")
    coroutine = make_tea()                       # NOTHING has run yet!
    print(f"  Calling make_tea() gave us: {type(coroutine).__name__}")
    result = await coroutine                     # NOW it runs
    print(f"  Awaiting it returned: {result!r}")
    # GOTCHA: forgetting "await" is the #1 async bug. You'd get a coroutine
    #         object instead of a result, and a "never awaited" warning.


# =============================================================================
# 2. SEQUENTIAL AWAITS VS asyncio.gather
# =============================================================================
async def fetch(name, delay):
    """Pretend to download something that takes `delay` seconds."""
    await asyncio.sleep(delay)          # waiting for the "network"
    return f"{name} ({delay}s)"


async def section_2_gather():
    header("2. Sequential awaits vs asyncio.gather")

    start = time.perf_counter()
    a = await fetch("users", 0.2)       # wait 0.2 s...
    b = await fetch("orders", 0.2)      # ...then ANOTHER 0.2 s
    c = await fetch("products", 0.2)    # ...then another
    print(f"  One after another: {[a, b, c]}")
    print(f"  took {time.perf_counter() - start:.2f} s   (0.2 + 0.2 + 0.2)")

    start = time.perf_counter()
    # gather() runs all three AT THE SAME TIME and returns their results
    # as a list, in the SAME ORDER we passed them in.
    results = await asyncio.gather(
        fetch("users", 0.2),
        fetch("orders", 0.2),
        fetch("products", 0.2),
    )
    print(f"  With gather:       {results}")
    print(f"  took {time.perf_counter() - start:.2f} s   (all three waits overlap)")

    # gather with a generator expression - the usual way for many items.
    # The * "unpacks" the coroutines into separate arguments.
    pages = await asyncio.gather(*(fetch(f"page{i}", 0.1) for i in range(5)))
    print(f"  5 pages concurrently: {len(pages)} results")


# =============================================================================
# 3. TASKS: START NOW, AWAIT LATER
# =============================================================================
async def section_3_tasks():
    header("3. Tasks - start now, collect the result later")

    # create_task() schedules the coroutine to start at the next "await".
    # We get a Task object back immediately.
    task = asyncio.create_task(fetch("report", 0.2))
    print(f"  Task created. Done yet? {task.done()}")

    # While the task waits for its "download", we can do other async work.
    await asyncio.sleep(0.1)
    print("  Did some other work for 0.1 s...")

    result = await task                 # wait for the task (only 0.1 s more)
    print(f"  Task result: {result}. Done now? {task.done()}")

    # PRO TIP: Python 3.11+ has TaskGroup - if any task fails, the others are
    #          cancelled automatically and errors are raised together.
    if sys.version_info >= (3, 11):
        async with asyncio.TaskGroup() as group:
            t1 = group.create_task(fetch("a", 0.1))
            t2 = group.create_task(fetch("b", 0.1))
        # When the "async with" block ends, every task in the group is done.
        print(f"  TaskGroup results: {t1.result()}, {t2.result()}")
    else:
        print("  (TaskGroup needs Python 3.11+ - skipped on this version)")


# =============================================================================
# 4. HANDLING ERRORS IN CONCURRENT CODE
# =============================================================================
async def flaky(n):
    await asyncio.sleep(0.05)
    if n == 2:
        raise ValueError(f"item {n} failed")
    return n * 10


async def section_4_errors():
    header("4. Handling errors with gather")

    # By default the FIRST exception propagates out of gather.
    try:
        await asyncio.gather(flaky(1), flaky(2), flaky(3))
    except ValueError as error:
        print(f"  gather raised: {error}")

    # return_exceptions=True puts exceptions INTO the result list instead,
    # so one failure doesn't hide the successful results.
    results = await asyncio.gather(flaky(1), flaky(2), flaky(3), return_exceptions=True)
    for item in results:
        if isinstance(item, Exception):
            print(f"  failed:    {item!r}")
        else:
            print(f"  succeeded: {item}")


# =============================================================================
# 5. TIMEOUTS
# =============================================================================
async def section_5_timeouts():
    header("5. Timeouts - never wait forever")

    try:
        # wait_for() cancels the operation if it takes longer than `timeout`.
        result = await asyncio.wait_for(fetch("slow server", 1.0), timeout=0.2)
        print(f"  Got {result}")
    except asyncio.TimeoutError:
        # NOTE: on Python 3.11+ asyncio.TimeoutError is the built-in TimeoutError.
        print("  The slow server took too long - gave up after 0.2 s")

    result = await asyncio.wait_for(fetch("fast server", 0.05), timeout=0.2)
    print(f"  Got {result} in time")

    # PRO TIP: on 3.11+ you can time out a whole BLOCK of code:
    #              async with asyncio.timeout(0.2):
    #                  await step_one()
    #                  await step_two()


# =============================================================================
# 6. LIMITING CONCURRENCY WITH A SEMAPHORE
# =============================================================================
async def section_6_semaphore():
    header("6. Semaphore - at most N tasks at a time")

    limit = asyncio.Semaphore(3)        # at most 3 "connections" at once
    in_flight = 0
    peak = 0

    async def polite_fetch(i):
        nonlocal in_flight, peak
        async with limit:               # wait here if 3 are already inside
            in_flight += 1
            peak = max(peak, in_flight)
            await asyncio.sleep(0.05)
            in_flight -= 1
            return i

    start = time.perf_counter()
    results = await asyncio.gather(*(polite_fetch(i) for i in range(9)))
    print(f"  Fetched {len(results)} items, never more than {peak} at once")
    print(f"  took {time.perf_counter() - start:.2f} s   (9 items / 3 at a time = 3 rounds)")
    # NOTE: in_flight += 1 is safe here WITHOUT a lock - asyncio only switches
    #       tasks at an "await", and there's no await in the middle of it.


# =============================================================================
# 7. ASYNC GENERATORS, async for AND ASYNC COMPREHENSIONS
# =============================================================================
async def ticker(count, delay=0.02):
    """An ASYNC GENERATOR: an async def that uses yield."""
    for i in range(count):
        await asyncio.sleep(delay)      # e.g. waiting for the next message
        yield i


async def section_7_async_iteration():
    header("7. Async generators and async for")
    async for tick in ticker(3):        # async for = loop over an async iterable
        print(f"  tick {tick}")

    squares = [t * t async for t in ticker(5)]          # async comprehension
    evens = [t async for t in ticker(6) if t % 2 == 0]  # with a filter
    print(f"  squares: {squares}")
    print(f"  evens:   {evens}")


# =============================================================================
# 8. CALLING BLOCKING CODE: asyncio.to_thread
# =============================================================================
def blocking_io(seconds):
    """A NORMAL (non-async) function that blocks, e.g. an old library call."""
    time.sleep(seconds)
    return f"blocking job done after {seconds}s"


async def section_8_to_thread():
    header("8. Running blocking code without freezing the loop")

    start = time.perf_counter()
    # GOTCHA: calling blocking_io(0.2) directly here would FREEZE every task.
    #         to_thread runs it in a worker thread and lets us await it.
    results = await asyncio.gather(
        asyncio.to_thread(blocking_io, 0.2),
        asyncio.to_thread(blocking_io, 0.2),
        fetch("async work", 0.2),
    )
    for r in results:
        print(f"  {r}")
    print(f"  took {time.perf_counter() - start:.2f} s   (all overlapped)")

    # PRO TIP: to_thread is shorthand for:
    #     loop = asyncio.get_running_loop()
    #     await loop.run_in_executor(None, blocking_io, 0.2)
    # Pass a ProcessPoolExecutor instead of None for CPU-heavy work.


# =============================================================================
# 9. PRO CORNER - WHAT AWAIT REALLY DOES
# =============================================================================
class Ready:
    """A hand-made awaitable: __await__ must return an iterator."""

    def __await__(self):
        # A bare yield hands control to the event loop for one round.
        yield
        return "custom awaitable finished"


async def section_9_pro_corner():
    header("9. Pro corner")

    # Coroutines are built on the same machinery as generators. We can drive
    # one by hand: send(None) runs it until it finishes (raising StopIteration).
    async def add(a, b):
        return a + b

    coro = add(2, 3)
    try:
        coro.send(None)
    except StopIteration as stop:
        print(f"  Driving a coroutine by hand: StopIteration.value = {stop.value}")

    print(f"  Our own awaitable says: {await Ready()}")

    # Cancellation is delivered as an exception INSIDE the task.
    async def worker():
        try:
            await asyncio.sleep(10)
        except asyncio.CancelledError:
            print("  worker: got CancelledError - cleaning up")
            raise                       # always re-raise after cleaning up!

    task = asyncio.create_task(worker())
    await asyncio.sleep(0.01)           # let the worker start
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        print(f"  task.cancelled() = {task.cancelled()}")

    # Thousands of concurrent tasks are cheap - they're just objects, not threads.
    start = time.perf_counter()
    await asyncio.gather(*(asyncio.sleep(0.1) for _ in range(10_000)))
    print(f"  10,000 concurrent sleeps took {time.perf_counter() - start:.2f} s")

    loop = asyncio.get_running_loop()
    print(f"  Event loop class: {type(loop).__name__}")


# =============================================================================
# RECAP
# =============================================================================
def recap():
    header("Recap - today you learned:")
    print("- async def creates a coroutine; await runs it and waits for the result")
    print("- asyncio.run(main()) starts the event loop - call it once")
    print("- gather() / create_task() run coroutines concurrently")
    print("- wait_for() adds timeouts; Semaphore limits concurrency")
    print("- async for / async comprehensions iterate async generators")
    print("- Never block the loop: await asyncio.sleep, use asyncio.to_thread")
    print("\nNext up: Day 46 - HTTP & APIs. See you there!")


async def main():
    """The single entry point coroutine - it awaits every section in order."""
    await section_1_first_coroutine()
    await section_2_gather()
    await section_3_tasks()
    await section_4_errors()
    await section_5_timeouts()
    await section_6_semaphore()
    await section_7_async_iteration()
    await section_8_to_thread()
    await section_9_pro_corner()


if __name__ == "__main__":
    # asyncio.run() creates an event loop, runs main() until it finishes,
    # then closes the loop. This is THE way to start an async program.
    asyncio.run(main())
    recap()
