"""
Day 18 - Recursion
==================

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
"""

import sys
import time
from functools import lru_cache

# =============================================================================
# 1. WHAT IS RECURSION?
# =============================================================================
print("=" * 60)
print("1. What is recursion?")
print("=" * 60)


def countdown(n):
    # BASE CASE: the simplest situation - answer it directly and STOP.
    if n == 0:
        print("Liftoff!")
        return
    # Otherwise do one small piece of work...
    print(n)
    # ...and hand a SMALLER problem to... ourselves!
    countdown(n - 1)


countdown(3)

# NOTE: Each call works on a smaller n (3, 2, 1, 0), so we always reach the
#       base case. Without that guarantee the function would never stop.


# =============================================================================
# 2. BASE CASE + RECURSIVE CASE (FACTORIAL)
# =============================================================================
print()
print("=" * 60)
print("2. Base case + recursive case")
print("=" * 60)


def factorial(n):
    """Return n! = n * (n-1) * ... * 1   (and 0! = 1)."""
    if n <= 1:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case: n! = n * (n-1)!


print("5! =", factorial(5))         # 120
print("10! =", factorial(10))       # 3628800

# GOTCHA: forgetting 'return' in the recursive case is a classic bug:
#             n * factorial(n - 1)        <- computed, then thrown away!
#         The function would return None.


# =============================================================================
# 3. WATCHING THE CALL STACK
# =============================================================================
print()
print("=" * 60)
print("3. Watching the call stack")
print("=" * 60)


def factorial_traced(n, depth=0):
    indent = "    " * depth              # deeper calls are indented more
    print(f"{indent}factorial({n}) called")
    if n <= 1:
        print(f"{indent}base case -> return 1")
        return 1
    result = n * factorial_traced(n - 1, depth + 1)
    print(f"{indent}factorial({n}) returns {result}")
    return result


factorial_traced(4)

# NOTE: Read the output top to bottom. The calls go DOWN until the base case,
#       then the results come back UP. While factorial(1) runs, the frames for
#       factorial(4), (3) and (2) are all paused, waiting - that's the call stack.


# =============================================================================
# 4. THE RECURSION LIMIT
# =============================================================================
print()
print("=" * 60)
print("4. The recursion limit")
print("=" * 60)

print("Recursion limit:", sys.getrecursionlimit())   # usually 1000


def no_base_case(n):
    return no_base_case(n + 1)       # never stops on its own!


try:
    no_base_case(0)
except RecursionError as error:
    # We catch the error so the lesson can continue (try/except: Day 22).
    print("RecursionError ->", error)

# GOTCHA: sys.setrecursionlimit(1_000_000) looks like a fix but can crash
#         Python for real (a C stack overflow). Prefer a loop instead.


# =============================================================================
# 5. RECURSION ON NESTED DATA
# =============================================================================
print()
print("=" * 60)
print("5. Recursion on nested data")
print("=" * 60)


def total(items):
    """Add up numbers in a list that can contain lists, to any depth."""
    result = 0
    for item in items:
        if isinstance(item, list):   # a sub-list? it's the same problem, smaller
            result += total(item)
        else:                        # a plain number: just add it
            result += item
    return result


nested = [1, [2, 3], [4, [5, [6]]]]
print("total of", nested, "=", total(nested))   # 21

# A "file system" made of dicts: folders map names to sub-folders (dicts)
# or to file sizes (numbers).
file_system = {
    "notes.txt": 4,
    "photos": {
        "cat.jpg": 120,
        "holiday": {"beach.jpg": 300, "sunset.jpg": 280},
    },
    "code": {"lesson.py": 12, "empty_folder": {}},
}


def folder_size(folder):
    size = 0
    for name, content in folder.items():
        if isinstance(content, dict):    # a sub-folder -> recurse
            size += folder_size(content)
        else:                            # a file -> add its size
            size += content
    return size


def print_tree(folder, depth=0):
    for name, content in folder.items():
        if isinstance(content, dict):
            print("    " * depth + f"[{name}/]  {folder_size(content)} KB")
            print_tree(content, depth + 1)
        else:
            print("    " * depth + f"{name}  {content} KB")


print_tree(file_system)
print("Total size:", folder_size(file_system), "KB")   # 716


# =============================================================================
# 6. MEMOIZATION - REMEMBERING ANSWERS
# =============================================================================
print()
print("=" * 60)
print("6. Memoization")
print("=" * 60)

call_count = 0


def fib_naive(n):
    global call_count            # just for counting calls in this demo
    call_count += 1
    if n < 2:                    # base cases: fib(0) = 0, fib(1) = 1
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


start = time.perf_counter()
answer = fib_naive(25)
elapsed = time.perf_counter() - start
print(f"fib_naive(25) = {answer}  ({call_count:,} calls, {elapsed:.3f}s)")


# The SAME function with a cache in front of it. @lru_cache is a "decorator"
# (Day 28) - it wraps fib so each answer is computed only once.
@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


start = time.perf_counter()
answer = fib(25)
elapsed = time.perf_counter() - start
print(f"fib(25) with lru_cache = {answer}  ({elapsed:.6f}s)")
print("fib(100) =", fib(100))     # instant - impossible with fib_naive
print("cache info:", fib.cache_info())   # hits, misses, maxsize, currsize

# The same idea by hand, with a dictionary as the memory:
def fib_memo(n, memo=None):
    if memo is None:              # GOTCHA: never use memo={} as a default (Day 15)
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
    return memo[n]


print("fib_memo(50) =", fib_memo(50))   # 12586269025


# =============================================================================
# 7. RECURSION OR A LOOP?
# =============================================================================
print()
print("=" * 60)
print("7. Recursion or a loop?")
print("=" * 60)


def factorial_loop(n):
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


print("loop 5! =", factorial_loop(5))

try:
    factorial(1500)               # 1500 frames deep - over the limit
except RecursionError:
    print("factorial(1500) recursive -> RecursionError")
digits = len(str(factorial_loop(1500)))
print(f"factorial_loop(1500) works fine -> a number with {digits:,} digits")

# PRO TIP: since Python 3.11 (and security releases of older versions),
#          converting an int with more than 4300 digits to a string raises
#          ValueError, to stop denial-of-service attacks via huge numbers.
#          sys.set_int_max_str_digits() changes the limit. 1500! has 4115
#          digits, just under it - that's why we didn't use 5000! here.

# NOTE: For flat problems like factorial, a loop is simpler and has no depth
#       limit. Save recursion for nested data and divide-and-conquer problems.


# =============================================================================
# 8. PRO CORNER - explicit stacks, divide & conquer, backtracking
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)


# PRO TIP: any recursion can become a loop with an EXPLICIT stack (a list).
#          The stack lives on the heap, so depth is limited only by memory.
def total_iterative(items):
    result = 0
    stack = [items]
    while stack:
        current = stack.pop()
        for item in current:
            if isinstance(item, list):
                stack.append(item)
            else:
                result += item
    return result


deep = [1]
for _ in range(5000):             # build a list nested 5000 levels deep
    deep = [deep, 1]
try:
    total(deep)
except RecursionError:
    print("recursive total(deep) -> RecursionError")
print("iterative total(deep) =", total_iterative(deep))   # 5001


# PRO TIP: divide and conquer - merge sort splits, recurses, then merges.
#          Depth is only log2(n), so recursion is perfectly safe here.
def merge_sort(values):
    if len(values) <= 1:                  # base case: already sorted
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle])    # sort each half recursively
    right = merge_sort(values[middle:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):   # merge two sorted lists
        if left[i] <= right[j]:           # <= keeps the sort stable
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]


print("merge_sort:", merge_sort([38, 27, 43, 3, 9, 82, 10]))


# PRO TIP: backtracking - build a solution step by step, undo, try the next.
def subsets(items):
    """Return every subset (the "power set") of items."""
    if not items:
        return [[]]                       # base case: one subset - the empty one
    rest = subsets(items[1:])             # all subsets WITHOUT the first item
    return rest + [[items[0]] + s for s in rest]   # ...plus each one WITH it


print("subsets of [a, b, c]:", subsets(["a", "b", "c"]))

# PRO TIP: Python never optimises tail calls - this "tail recursive" version
#          still uses one frame per call, so it fails at the same depth.
def factorial_tail(n, acc=1):
    return acc if n <= 1 else factorial_tail(n - 1, acc * n)


try:
    factorial_tail(5000)
except RecursionError:
    print("factorial_tail(5000) -> RecursionError (no tail-call optimisation)")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- A recursive function calls itself on a smaller problem")
print("- Every recursion needs a base case it is guaranteed to reach")
print("- Each call adds a frame to the call stack (limit ~1000 deep)")
print("- Recursion fits nested data: folders, nested lists, trees")
print("- lru_cache memoizes results and can turn exponential into linear time")
print("- Deep or flat problems -> use a loop (or an explicit stack)")
print("\nNext up: Day 19 - Modules & Packages. See you there!")
