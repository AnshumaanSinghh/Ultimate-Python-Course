"""
Day 44 - Concurrency: Threads & Processes
=========================================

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

IMPORTANT - why this file is organised into functions
-----------------------------------------------------
On Windows and macOS, every new PROCESS starts a fresh Python interpreter that
RE-IMPORTS this file. Any code at the top level (outside functions) would run
again in every child process. So each section lives in its own function, and
they are all called from main() under:

    if __name__ == "__main__":
        main()

Child processes import this file under a different name ("__mp_main__"), so
the guard stops them from re-running the whole lesson.
"""

import os
import queue
import sys
import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from multiprocessing import Process


def header(title):
    """Print a section divider (a small helper so the lesson stays tidy)."""
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


# =============================================================================
# HELPER "WORK" FUNCTIONS
# =============================================================================
# GOTCHA: functions used by PROCESSES must live at the TOP LEVEL of the module.
#         Python sends them to the child by name ("pickling"), so a lambda or a
#         function defined inside another function can't be sent.

def fake_download(name, seconds=0.2):
    """Pretend to download something: we just WAIT (I/O-bound work)."""
    time.sleep(seconds)          # sleeping = waiting, like waiting for a network reply
    return f"{name} downloaded"


def cpu_task(n):
    """Keep the CPU busy (CPU-bound work): add up the squares below n."""
    return sum(i * i for i in range(n))


def child_process_job(label):
    """A tiny job that runs inside a separate process."""
    # os.getpid() is the process ID - a different number for every process.
    print(f"  [child] {label} running in process {os.getpid()}")


# =============================================================================
# 1. CONCURRENCY VS PARALLELISM
# =============================================================================
def section_1_why_concurrency():
    header("1. Why concurrency? Waiting in sequence vs waiting together")

    # Doing three "downloads" one after another: each waits 0.2 s.
    start = time.perf_counter()          # perf_counter() = a precise stopwatch
    for name in ["a.txt", "b.txt", "c.txt"]:
        fake_download(name)
    sequential = time.perf_counter() - start
    print(f"Sequential: 3 downloads took {sequential:.2f} s   (about 3 x 0.2)")

    # Doing the same three downloads in THREADS: the waiting overlaps.
    start = time.perf_counter()
    threads = [threading.Thread(target=fake_download, args=(name,)) for name in ["a.txt", "b.txt", "c.txt"]]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    threaded = time.perf_counter() - start
    print(f"Threaded:   3 downloads took {threaded:.2f} s   (about 1 x 0.2)")
    # NOTE: CONCURRENCY = tasks overlap in time (one cook juggling dishes).
    #       PARALLELISM = tasks run at the very same instant (several cooks).


# =============================================================================
# 2. THREADS: start() AND join()
# =============================================================================
def greet(name, delay):
    """Print a greeting after a short delay, showing which thread ran it."""
    time.sleep(delay)
    # threading.current_thread().name tells us which thread is running this line.
    print(f"  Hello {name} from {threading.current_thread().name}")


def section_2_threads():
    header("2. Threads: start() and join()")

    # Create a Thread object. target = the function to run, args = its arguments.
    # GOTCHA: args must be a TUPLE - note the trailing comma in ("Ana",) when
    #         there's only one argument. Here we pass two, so no trick needed.
    t1 = threading.Thread(target=greet, args=("Ana", 0.10), name="Worker-1")
    t2 = threading.Thread(target=greet, args=("Ben", 0.05), name="Worker-2")

    t1.start()       # start() runs greet() in the background and returns at once
    t2.start()
    print("  Main thread keeps going while the workers sleep...")

    t1.join()        # join() WAITS for the thread to finish
    t2.join()
    print("  Both workers finished.")
    # NOTE: Ben printed first even though he started second - his delay was
    #       shorter. Thread order is NOT guaranteed; never rely on it.

    # GOTCHA: t.run() would call greet() in the MAIN thread - no concurrency.
    #         Always call t.start().

    # PRO TIP: daemon=True threads are killed automatically when the program
    #          exits. Handy for background helpers, but they can be stopped
    #          mid-task, so never use them for work that must complete.


# =============================================================================
# 3. RACE CONDITIONS AND LOCKS
# =============================================================================
counter = 0                     # shared data that every thread will update
counter_lock = threading.Lock()


def add_unsafely(times):
    """Increment the shared counter WITHOUT a lock (buggy on purpose)."""
    global counter
    for _ in range(times):
        value = counter          # 1. READ the current value
        time.sleep(0)            # (gives other threads a chance to run right here)
        counter = value + 1      # 2. ADD and WRITE - may overwrite another thread's update!


def add_safely(times):
    """Increment the shared counter WITH a lock (correct)."""
    global counter
    for _ in range(times):
        with counter_lock:       # only ONE thread at a time can be inside this block
            value = counter
            time.sleep(0)
            counter = value + 1
        # The lock is released automatically when the "with" block ends -
        # even if an error happens inside it.


def run_counter_threads(worker, threads=4, times=500):
    """Reset the counter, run `threads` workers, and return the final count."""
    global counter
    counter = 0
    pool = [threading.Thread(target=worker, args=(times,)) for _ in range(threads)]
    for t in pool:
        t.start()
    for t in pool:
        t.join()
    return counter


def section_3_race_conditions():
    header("3. Race conditions and locks")
    expected = 4 * 500
    unsafe = run_counter_threads(add_unsafely)
    safe = run_counter_threads(add_safely)
    print(f"  Expected total:     {expected}")
    print(f"  Without a lock got: {unsafe}   <- updates were LOST")
    print(f"  With a lock got:    {safe}")
    # NOTE: "counter += 1" looks like one step but is really READ, ADD, WRITE.
    #       If two threads both read 7, both write 8 - one increment vanishes.
    #       That's a RACE CONDITION: the result depends on timing.
    # PRO TIP: we added time.sleep(0) to make the race happen reliably. In real
    #          code the race is rarer - which makes it MORE dangerous, because
    #          it slips through testing and appears in production.


# =============================================================================
# 4. PRODUCER / CONSUMER WITH queue.Queue
# =============================================================================
STOP = None   # a "sentinel" value that means: no more work, please stop


def producer(jobs, items):
    """Put work items into the queue, then one STOP per consumer."""
    for item in items:
        jobs.put(item)


def consumer(jobs, results, name):
    """Take jobs from the queue until we receive the STOP sentinel."""
    while True:
        item = jobs.get()             # waits (blocks) if the queue is empty
        if item is STOP:
            jobs.task_done()
            break
        results.put(f"{name} squared {item} -> {item * item}")
        jobs.task_done()              # tell the queue this job is finished


def section_4_queues():
    header("4. Producer / consumer with queue.Queue")
    jobs = queue.Queue()              # thread-safe: it does the locking for us
    results = queue.Queue()

    workers = [threading.Thread(target=consumer, args=(jobs, results, f"C{i}")) for i in range(2)]
    for w in workers:
        w.start()

    producer(jobs, [1, 2, 3, 4, 5])
    for _ in workers:                 # one STOP for each consumer
        jobs.put(STOP)

    jobs.join()                       # wait until every item has been task_done()
    for w in workers:
        w.join()

    lines = []
    while not results.empty():
        lines.append(results.get())
    for line in sorted(lines, key=lambda s: int(s.split()[-1])):
        print("  " + line)
    # PRO TIP: queue.Queue(maxsize=10) makes put() block when full - natural
    #          "back-pressure" so a fast producer can't flood memory.


# =============================================================================
# 5. THE EASY WAY: concurrent.futures.ThreadPoolExecutor
# =============================================================================
def might_fail(n):
    """Raise an error for one input so we can see how futures report errors."""
    if n == 3:
        raise ValueError("3 is unlucky")
    return n * 10


def section_5_thread_pool():
    header("5. ThreadPoolExecutor - a pool of reusable worker threads")
    names = ["page1", "page2", "page3", "page4", "page5"]

    start = time.perf_counter()
    # The "with" block creates the pool and waits for all work when it ends.
    with ThreadPoolExecutor(max_workers=5) as pool:
        # map() works like the built-in map, but runs the calls concurrently.
        # Results come back IN THE SAME ORDER as the inputs.
        results = list(pool.map(fake_download, names))
    print(f"  {results}")
    print(f"  5 downloads with a pool took {time.perf_counter() - start:.2f} s")

    # submit() schedules ONE call and immediately returns a Future -
    # a placeholder for a result that isn't ready yet.
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(might_fail, n): n for n in [1, 2, 3, 4]}
        # as_completed() yields each future as soon as it FINISHES (any order).
        for future in as_completed(futures):
            n = futures[future]
            try:
                print(f"  might_fail({n}) = {future.result()}")
            except ValueError as error:
                # GOTCHA: an exception inside a worker is stored in the future
                #         and re-raised when you call .result(). If you never
                #         call .result(), the error disappears silently!
                print(f"  might_fail({n}) raised: {error}")


# =============================================================================
# 6. PROCESSES: multiprocessing AND ProcessPoolExecutor
# =============================================================================
def section_6_processes():
    header("6. Processes - separate interpreters, separate memory")
    print(f"  [main]  running in process {os.getpid()}")

    # A Process works just like a Thread, but runs in a NEW Python interpreter.
    p = Process(target=child_process_job, args=("Process demo",))
    p.start()
    p.join()
    print(f"  Child exit code: {p.exitcode}   (0 means success)")

    # ProcessPoolExecutor has exactly the same interface as ThreadPoolExecutor.
    with ProcessPoolExecutor(max_workers=2) as pool:
        squares = list(pool.map(cpu_task, [10, 100, 1000]))
    print(f"  Sum of squares below 10, 100, 1000: {squares}")
    # NOTE: arguments and results are PICKLED (converted to bytes) to travel
    #       between processes. Send small things; big data makes it slow.


# =============================================================================
# 7. THE GIL: CPU-BOUND WORK WITH THREADS VS PROCESSES
# =============================================================================
def time_it(label, func):
    start = time.perf_counter()
    func()
    elapsed = time.perf_counter() - start
    print(f"  {label:<28} {elapsed:.2f} s")
    return elapsed


def section_7_gil():
    header("7. The GIL - CPU-bound work: threads vs processes")
    jobs = [2_000_000] * 4          # four equal chunks of number crunching

    def sequential():
        return [cpu_task(n) for n in jobs]

    with ThreadPoolExecutor(max_workers=4) as thread_pool, ProcessPoolExecutor(max_workers=4) as process_pool:
        # Warm-up: starting worker processes takes time (a new interpreter each).
        # We start them BEFORE timing so we measure the work, not the start-up.
        # PRO TIP: that's also why real programs create ONE pool and reuse it.
        list(process_pool.map(cpu_task, [1] * 4))

        time_it("Sequential (1 thread):", sequential)
        time_it("4 threads:", lambda: list(thread_pool.map(cpu_task, jobs)))
        time_it("4 processes:", lambda: list(process_pool.map(cpu_task, jobs)))

    print("  Threads are NOT faster for pure-Python math: the GIL lets only one")
    print("  thread run Python bytecode at a time. Processes each have their own")
    print("  interpreter (and GIL), so they can use several CPU cores at once.")
    print("  (Exact times depend on your machine and how many cores it has.)")


# =============================================================================
# 8. PRO CORNER
# =============================================================================
def section_8_pro_corner():
    header("8. Pro corner")

    # PRO TIP: "+=" is several bytecode instructions - a thread switch can
    #          happen between any two of them. That's the root of the race.
    import dis
    print("  Bytecode for 'counter += 1':")
    for instruction in dis.get_instructions("counter += 1"):
        if instruction.opname not in ("RESUME", "RETURN_CONST", "RETURN_VALUE", "LOAD_CONST", "NOP"):
            print(f"    {instruction.opname} {instruction.argrepr}")

    # The interpreter asks the running thread to release the GIL every few ms.
    print(f"  GIL switch interval: {sys.getswitchinterval() * 1000:.0f} ms")
    print(f"  CPU cores reported by the OS: {os.cpu_count()}")

    # Python 3.13+ has an optional free-threaded (no-GIL) build.
    gil_check = getattr(sys, "_is_gil_enabled", None)
    if gil_check is None:
        print("  This Python is older than 3.13: the GIL is always on.")
    else:
        print(f"  GIL enabled in this interpreter: {gil_check()}")

    # A Semaphore limits how many threads may do something at once - e.g.
    # "at most 2 simultaneous connections to this server".
    gate = threading.Semaphore(2)
    active = []
    peak = [0]
    peak_lock = threading.Lock()

    def limited(i):
        with gate:
            with peak_lock:
                active.append(i)
                peak[0] = max(peak[0], len(active))
            time.sleep(0.05)
            with peak_lock:
                active.remove(i)

    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(limited, range(6)))
    print(f"  6 threads, Semaphore(2): at most {peak[0]} ran inside at once")

    # An Event is a one-shot signal that threads can wait for.
    ready = threading.Event()
    threading.Timer(0.05, ready.set).start()   # set the event after 50 ms
    print(f"  Event received before timeout: {ready.wait(timeout=2)}")


# =============================================================================
# RECAP
# =============================================================================
def recap():
    header("Recap - today you learned:")
    print("- I/O-bound work (waiting) -> threads; CPU-bound work (computing) -> processes")
    print("- threading.Thread(target=..., args=(...)).start() ... .join()")
    print("- Shared data + threads = race conditions; protect it with a Lock")
    print("- queue.Queue passes work between threads safely")
    print("- concurrent.futures: ThreadPoolExecutor / ProcessPoolExecutor, map, submit")
    print("- Process code must sit under: if __name__ == '__main__':")
    print("\nNext up: Day 45 - Async Python. See you there!")


def main():
    section_1_why_concurrency()
    section_2_threads()
    section_3_race_conditions()
    section_4_queues()
    section_5_thread_pool()
    section_6_processes()
    section_7_gil()
    section_8_pro_corner()
    recap()


# GOTCHA: this guard is REQUIRED when using processes on Windows and macOS.
if __name__ == "__main__":
    main()
