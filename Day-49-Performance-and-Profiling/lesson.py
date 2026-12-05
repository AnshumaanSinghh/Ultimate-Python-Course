"""
Day 49 - Performance & Profiling
================================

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

The timings printed by this file depend on your computer - compare them with
each other, not with someone else's numbers. Sizes are kept small so the
whole lesson runs in a few seconds.
"""

import cProfile
import io
import pstats
import sys
import time
import timeit
import tracemalloc
from collections import deque
from functools import lru_cache


def header(title):
    """Print a section divider."""
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


def best_of(stmt, setup="pass", number=1000, repeat=5, globals_=None):
    """Time `stmt` with timeit and return the best time PER RUN in microseconds.

    PRO TIP: take the MINIMUM of several repeats - noise (other programs,
    the OS) can only make code slower, never faster.
    """
    times = timeit.repeat(stmt, setup=setup, number=number, repeat=repeat, globals=globals_)
    return min(times) / number * 1_000_000


# =============================================================================
# 1. MEASURE FIRST
# =============================================================================
def section_1_measure():
    header("1. Measure first - never guess")

    # The simplest stopwatch: perf_counter() before and after.
    start = time.perf_counter()
    total = sum(range(1_000_000))
    elapsed = time.perf_counter() - start
    print(f"  sum(range(1_000_000)) = {total} took {elapsed * 1000:.1f} ms")
    # NOTE: perf_counter is the most precise clock for measuring durations.
    #       time.time() can jump if the system clock changes - don't use it here.

    # timeit runs a snippet MANY times, which gives far more reliable numbers
    # for small pieces of code.
    us = best_of("sorted(data)", setup="import random; data = [random.random() for _ in range(1000)]", number=200)
    print(f"  Sorting 1,000 floats takes about {us:.0f} microseconds")
    print('  Command-line version:  python -m timeit "sorted(range(1000))"')


# =============================================================================
# 2. BIG-O IN PRACTICE: LIST VS SET MEMBERSHIP
# =============================================================================
def section_2_big_o():
    header("2. Big-O in practice - 'in' on a list vs a set")
    for n in (100, 1_000, 10_000):
        data_list = list(range(n))
        data_set = set(data_list)
        target = n - 1                       # worst case for the list: the last item
        list_us = best_of("target in data_list", number=200, globals_=locals())
        set_us = best_of("target in data_set", number=200, globals_=locals())
        print(f"  n={n:>6}:  list {list_us:8.2f} us   set {set_us:6.3f} us")
    print("  The list time grows with n (O(n) - it checks items one by one).")
    print("  The set time stays flat (O(1) - it jumps straight to the item by hash).")
    # GOTCHA: building the set costs O(n) once - worth it only if you check
    #         membership MANY times.


# =============================================================================
# 3. PICK THE RIGHT DATA STRUCTURE
# =============================================================================
def section_3_data_structures():
    header("3. Choosing data structures")

    # Adding to the FRONT of a list shifts every item: O(n) each time.
    # A deque (double-ended queue) adds to either end in O(1).
    list_us = best_of("items.insert(0, 1)", setup="items = []", number=5000, repeat=3)
    deque_us = best_of("items.appendleft(1)", setup="from collections import deque; items = deque()", number=5000, repeat=3)
    print(f"  insert at front:  list.insert(0, x) {list_us:.3f} us   deque.appendleft(x) {deque_us:.3f} us")

    queue = deque([1, 2, 3])
    queue.append(4)          # add to the right
    queue.popleft()          # remove from the left in O(1) (list.pop(0) is O(n))
    print(f"  deque used as a queue: {list(queue)}")

    print("  Cheat sheet (average cost):")
    print("    list:  index O(1), append O(1), insert/pop at front O(n), 'in' O(n)")
    print("    deque: append/pop at BOTH ends O(1), index in the middle O(n)")
    print("    set:   add / remove / 'in' O(1)")
    print("    dict:  get / set / delete / 'in' O(1)")


# =============================================================================
# 4. BUILDING STRINGS: += VS join
# =============================================================================
def build_with_plus(n):
    text = ""
    for i in range(n):
        text += str(i) + ","      # may create a new string each time
    return text


def build_with_join(n):
    return ",".join(str(i) for i in range(n)) + ","


def section_4_strings():
    header("4. Building strings - += in a loop vs str.join")
    assert build_with_plus(500) == build_with_join(500)   # same result...
    plus_us = best_of("build_with_plus(2000)", number=50, globals_=globals())
    join_us = best_of("build_with_join(2000)", number=50, globals_=globals())
    print(f"  2,000 pieces:  +=  {plus_us:.0f} us    join  {join_us:.0f} us")
    print("  Strings are immutable, so += may copy the whole string every time.")
    print("  join() works out the final size once and copies each piece once.")
    # PRO TIP: CPython sometimes optimises "s += t" in place when nothing else
    #          refers to s, so the gap varies - but join is reliably fast on
    #          EVERY Python implementation (PyPy, etc.).


# =============================================================================
# 5. LET BUILT-INS DO THE LOOPING
# =============================================================================
def squares_loop(n):
    result = []
    for i in range(n):
        result.append(i * i)
    return result


def squares_comprehension(n):
    return [i * i for i in range(n)]


def total_loop(numbers):
    total = 0
    for x in numbers:
        total += x
    return total


def section_5_builtins():
    header("5. Built-ins and comprehensions beat hand-written loops")
    numbers = list(range(10_000))
    g = {**globals(), "numbers": numbers}
    print(f"  squares: for+append {best_of('squares_loop(10_000)', number=100, globals_=g):.0f} us"
          f"   comprehension {best_of('squares_comprehension(10_000)', number=100, globals_=g):.0f} us")
    print(f"  total:   for loop   {best_of('total_loop(numbers)', number=100, globals_=g):.0f} us"
          f"   sum()         {best_of('sum(numbers)', number=100, globals_=g):.0f} us")
    print("  Built-ins like sum(), min(), max(), sorted(), any() run their loop in C.")
    # PRO TIP: the comprehension skips looking up and calling result.append on
    #          every item. In a hot loop you can also cache a method in a local
    #          variable (append = result.append) - local variables are the
    #          fastest names to look up (LOAD_FAST in the bytecode).


# =============================================================================
# 6. CACHING RESULTS WITH lru_cache
# =============================================================================
def fib_slow(n):
    return n if n < 2 else fib_slow(n - 1) + fib_slow(n - 2)


@lru_cache(maxsize=None)
def fib_fast(n):
    return n if n < 2 else fib_fast(n - 1) + fib_fast(n - 2)


def section_6_caching():
    header("6. Caching - don't compute the same thing twice")
    start = time.perf_counter()
    slow = fib_slow(24)
    slow_ms = (time.perf_counter() - start) * 1000
    start = time.perf_counter()
    fast = fib_fast(24)
    fast_ms = (time.perf_counter() - start) * 1000
    print(f"  fib_slow(24) = {slow} in {slow_ms:.1f} ms   (about 75,000 calls)")
    print(f"  fib_fast(24) = {fast} in {fast_ms:.3f} ms   (25 calls, the rest come from the cache)")
    print(f"  {fib_fast.cache_info()}")
    # GOTCHA: lru_cache only works with HASHABLE arguments (no lists/dicts),
    #         and the function must always return the same result for the
    #         same input (no randomness, no reading files that change).


# =============================================================================
# 7. MEMORY: GENERATORS AND __slots__
# =============================================================================
class PointDict:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class PointSlots:
    __slots__ = ("x", "y")      # fixed attributes: no per-object __dict__

    def __init__(self, x, y):
        self.x = x
        self.y = y


def memory_of(factory, count=10_000):
    """Measure the memory (in KB) allocated while creating `count` objects."""
    tracemalloc.start()
    objects = [factory(i, i) for i in range(count)]
    current, _peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del objects
    return current / 1024


def section_7_memory():
    header("7. Memory - generators and __slots__")
    as_list = [i * i for i in range(100_000)]        # every value stored at once
    as_generator = (i * i for i in range(100_000))   # values made one at a time
    print(f"  list of 100,000 squares:  {sys.getsizeof(as_list):>8,} bytes (just the list itself)")
    print(f"  generator of the same:    {sys.getsizeof(as_generator):>8,} bytes")
    print(f"  ...and both sum to the same: {sum(as_list) == sum(as_generator)}")
    # NOTE: a generator can only be looped over ONCE.

    plain = memory_of(PointDict)
    slotted = memory_of(PointSlots)
    print(f"  10,000 normal objects:  {plain:7.0f} KB")
    print(f"  10,000 __slots__ objs:  {slotted:7.0f} KB   ({(1 - slotted / plain) * 100:.0f}% less)")


# =============================================================================
# 8. PROFILING: FIND THE REAL BOTTLENECK
# =============================================================================
def load_words():
    return [f"word{i % 300}" for i in range(3000)]


def count_unique_slow(words):
    unique = []
    for word in words:
        if word not in unique:          # 'in' on a LIST inside a loop: O(n^2)
            unique.append(word)
    return len(unique)


def report():
    words = load_words()
    return count_unique_slow(words)


def section_8_profiling():
    header("8. Profiling with cProfile - where does the time go?")
    profiler = cProfile.Profile()
    profiler.enable()
    report()
    profiler.disable()

    # pstats formats the results; we print the top functions by total time.
    buffer = io.StringIO()
    stats = pstats.Stats(profiler, stream=buffer)
    # strip_dirs() shows "lesson.py:233(...)" instead of the full folder path.
    stats.strip_dirs().sort_stats("tottime").print_stats(4)
    lines = [line for line in buffer.getvalue().splitlines() if line.strip()]
    start = next(i for i, line in enumerate(lines) if "ncalls" in line)
    for line in lines[start:start + 5]:
        print("  " + line.strip()[:100])
    print("  -> count_unique_slow is the hot spot. Fix: return len(set(words))")
    print("  Command-line version:  python -m cProfile -s tottime your_script.py")
    # PRO TIP: tottime = time spent INSIDE the function itself;
    #          cumtime = including everything it called.


# =============================================================================
# 9. PRO CORNER
# =============================================================================
def has_pair_with_sum_slow(numbers, target):
    """O(n^2): check every pair."""
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return True
    return False


def has_pair_with_sum_fast(numbers, target):
    """O(n): remember what we've seen in a set."""
    seen = set()
    for x in numbers:
        if target - x in seen:
            return True
        seen.add(x)
    return False


def section_9_pro_corner():
    header("9. Pro corner - the algorithm matters most")
    numbers = list(range(0, 4000, 2))     # even numbers only, so an odd target is never found
    g = {**globals(), "numbers": numbers}
    slow = best_of("has_pair_with_sum_slow(numbers, -1)", number=1, repeat=1, globals_=g)
    fast = best_of("has_pair_with_sum_fast(numbers, -1)", number=20, repeat=3, globals_=g)
    print(f"  pair-sum, 2,000 numbers:  O(n^2) {slow / 1000:.1f} ms   O(n) {fast / 1000:.2f} ms")
    print("  No micro-optimisation beats choosing a better algorithm.")

    # Look at the bytecode to understand WHY local names are fast.
    import dis
    def uses_global():
        return len
    ops = [ins.opname for ins in dis.get_instructions(uses_global) if "LOAD" in ins.opname]
    print(f"  A global name is loaded with: {ops}")
    print('  "Premature optimization is the root of all evil." - Donald Knuth')
    print("  Workflow: make it work -> make it right -> MEASURE -> make it fast.")
    # PRO TIP: when pure Python is truly too slow: NumPy (vectorised C loops),
    #          PyPy (a JIT), Cython/mypyc (compile to C), or multiprocessing
    #          for CPU-bound work (Day 44). Python 3.11 alone was ~25% faster
    #          than 3.10 - upgrading is the cheapest optimisation of all.


# =============================================================================
# RECAP
# =============================================================================
def recap():
    header("Recap - today you learned:")
    print("- Measure first: time.perf_counter, timeit (best of repeats), cProfile")
    print("- Big-O matters: 'in' is O(n) on a list but O(1) on a set or dict")
    print("- deque for queues, join() for strings, built-ins over manual loops")
    print("- lru_cache remembers results; generators and __slots__ save memory")
    print("- A better algorithm beats every micro-optimisation")
    print("\nNext up: Day 50 - the Capstone project. See you there!")


def main():
    section_1_measure()
    section_2_big_o()
    section_3_data_structures()
    section_4_strings()
    section_5_builtins()
    section_6_caching()
    section_7_memory()
    section_8_profiling()
    section_9_pro_corner()
    recap()


if __name__ == "__main__":
    main()
