# Day 18 - Recursion

> **Phase 2 - Data Structures & Functions** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 17 - Lambda & Functional Tools](../Day-17-Lambda-and-Functional-Tools/README.md) · [🏠 Course Home](../README.md) · [Day 19 - Modules & Packages ➡️](../Day-19-Modules-and-Packages/README.md)

---

## 🎯 What you'll learn today

- What **recursion** is: a function that calls itself
- The two parts every recursive function needs: a **base case** and a **recursive case**
- How the **call stack** works and why recursion has a depth limit
- How to use recursion on naturally nested data (folders, nested lists, trees)
- Why naive recursion can be very slow, and how **memoization** (`lru_cache`) fixes it
- When to choose recursion and when a loop is better

---

## 📖 Lesson

### 1. What is recursion?

A **recursive** function solves a problem by calling **itself** on a smaller
version of the same problem. Think of Russian nesting dolls: to find the smallest
doll, open the doll, and if there's another doll inside, do the same thing again.

```python
def countdown(n):
    if n == 0:                 # base case: stop here
        print("Liftoff!")
        return
    print(n)
    countdown(n - 1)           # recursive case: a smaller problem

countdown(3)
```

```
3
2
1
Liftoff!
```

### 2. Base case + recursive case

Every recursive function needs:

1. A **base case**: the simplest input, answered directly *without* recursion.
2. A **recursive case**: break the problem into a smaller piece and call yourself,
   moving **toward** the base case.

The classic example is factorial: `5! = 5 × 4 × 3 × 2 × 1`. Notice that
`5! = 5 × 4!`:

```python
def factorial(n):
    if n <= 1:                 # base case: 1! = 0! = 1
        return 1
    return n * factorial(n - 1)   # recursive case

print(factorial(5))            # 120
```

How it unfolds:

```
factorial(5) = 5 * factorial(4)
             = 5 * (4 * factorial(3))
             = 5 * (4 * (3 * factorial(2)))
             = 5 * (4 * (3 * (2 * factorial(1))))
             = 5 * (4 * (3 * (2 * 1)))          <- base case reached
             = 120                               <- results multiply back up
```

### 3. The call stack

Each function call gets a **stack frame** holding its local variables. Frames are
stacked like plates: a new call goes on top, and when it returns, it's removed.
During `factorial(5)`, five frames are waiting at once, each one waiting for
the call above it to finish.

### 4. The recursion limit

The stack can't grow forever. Python stops runaway recursion with a `RecursionError`
when it gets about **1000 frames deep** (by default):

```python
import sys
print(sys.getrecursionlimit())   # 1000

def forever(n):
    return forever(n + 1)        # no base case!

forever(0)   # RecursionError: maximum recursion depth exceeded
```

A missing or unreachable base case is the #1 recursion bug.

### 5. Recursion on nested data

Recursion shines when the **data itself is recursive**: a folder contains folders,
a list contains lists, a comment has replies that have replies.

```python
def total(items):
    """Sum numbers in a list that may contain lists, to any depth."""
    result = 0
    for item in items:
        if isinstance(item, list):
            result += total(item)   # a sub-list is the same problem, smaller
        else:
            result += item
    return result

print(total([1, [2, 3], [4, [5, [6]]]]))   # 21
```

Writing this with plain loops is much harder, because you don't know how deep
the nesting goes.

### 6. Memoization: remembering answers

The Fibonacci sequence (`0, 1, 1, 2, 3, 5, 8, ...`) has a beautiful recursive definition:

```python
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

But it's **terribly slow**. `fib(5)` computes `fib(3)` twice, `fib(2)` three times and so
on: the number of calls grows exponentially (`fib(30)` makes over 2.6 million calls).
**Memoization** stores each answer the first time, so it's never recomputed:

```python
from functools import lru_cache

@lru_cache(maxsize=None)     # the @ line "decorates" fib with a cache (Day 28)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(100))              # 354224848179261915075 - instantly
```

### 7. Recursion or a loop?

| Use recursion when... | Use a loop when... |
|----------------------|--------------------|
| The data is nested/tree-shaped (folders, JSON, HTML, org charts) | You're walking a flat sequence |
| The problem splits into smaller copies of itself (divide and conquer) | The depth could be large (thousands or more) |
| The recursive version is much clearer | Performance matters and the loop is just as clear |

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| No base case | `RecursionError: maximum recursion depth exceeded` | Always handle the simplest input first. |
| Recursive call doesn't get smaller (`f(n)` calls `f(n)`) | Infinite recursion → `RecursionError` | Make sure each call moves toward the base case. |
| Forgetting `return` before the recursive call | The function returns `None` | `return n * factorial(n - 1)`, not just `n * factorial(n - 1)`. |
| Using naive recursion for overlapping subproblems | Exponentially slow (fib(40) takes ages) | Memoize with `functools.lru_cache` or a dict. |
| Raising the limit with `sys.setrecursionlimit(10**6)` | Can crash the interpreter with a real stack overflow | Rewrite deep recursion as a loop with an explicit stack. |
| Mutable default for an accumulator (`def f(x, seen=[])`) | Results leak between calls | Use `seen=None` and create the list inside (Day 15). |

---

## 🧠 Pro Corner

**Python has no tail-call optimisation.** In languages like Scheme, a call in
"tail position" (`return f(n - 1, acc)`) reuses the current frame, so tail recursion
uses constant stack space. CPython deliberately doesn't do this: Guido van Rossum
preferred complete tracebacks. Every call costs a frame, so `factorial(5000)`
fails no matter how you write it. Deep recursion in Python should become iteration.

**Converting recursion to iteration.** Any recursion can be rewritten with an
**explicit stack** (a list you push to and pop from), which lives on the heap and
only limited by memory:

```python
def total_iterative(items):
    result, stack = 0, [items]
    while stack:
        current = stack.pop()
        for item in current:
            if isinstance(item, list):
                stack.append(item)
            else:
                result += item
    return result
```

**Why the limit exists.** Python frames are cheap heap objects, but each nested call
used to consume C stack in the interpreter loop. Exceeding the real C stack
segfaults the process. Since 3.11, pure-Python calls no longer consume C stack
("inlined" calls in the eval loop). 3.12 separated the Python recursion limit from
C-level recursion protection. Still, `setrecursionlimit` is a footgun. If you must go
deeper, a common trick is running the work in a `threading.Thread` after
`threading.stack_size(...)` raises the thread stack size.

**`lru_cache` details.** Arguments must be **hashable** (no lists). `fib.cache_info()`
reports hits, misses and size. `fib.cache_clear()` empties it. `maxsize=None` (or
`functools.cache` in 3.9+) means unbounded. A bounded LRU evicts the least recently
used entries. Caching methods with `lru_cache` keeps `self` alive (a memory leak
risk). Prefer `functools.cached_property` or a per-instance dict.

**Complexity.** Naive `fib(n)` is O(φⁿ) time (φ ≈ 1.618). Memoized it's O(n) time and
O(n) space. Bottom-up iteration (`a, b = b, a + b`) is O(n) time and O(1) space. This
is the essence of **dynamic programming**: top-down (memoized recursion) versus
bottom-up (a table filled by a loop).

**Classic recursive algorithms:** merge sort and quicksort (divide and conquer, O(n log n)),
binary search, tree/graph depth-first search, backtracking (permutations, N-queens,
Sudoku), and parsers for nested grammars like JSON. Python's `os.walk`, `copy.deepcopy`
and `json` all handle nested structures. `deepcopy` uses a memo dict to cope with
cycles. Try it on a list that contains itself.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Factorial | 🟢 |
| 2 | Sum of digits | 🟢 |
| 3 | Reverse a string | 🟢 |
| 4 | Power without `**` | 🟢 |
| 5 | Flatten a nested list | 🟡 |
| 6 | Recursive palindrome check | 🟡 |
| 7 | Count grid paths (memoization) | 🔴 |
| 8 | All permutations (backtracking) | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What are the two essential parts of a recursive function?</b></summary>

A **base case** that returns a result directly without recursing, and a **recursive
case** that calls the function on a smaller input that moves toward the base case.
</details>

<details>
<summary><b>Q2. Does Python support tail-call optimisation?</b></summary>

No. CPython creates a new frame for every call, even tail calls, which preserves full
tracebacks. Deep recursion therefore hits the recursion limit and should be converted
to a loop (possibly with an explicit stack).
</details>

<details>
<summary><b>Q3. What is memoization and when does it help?</b></summary>

Caching a function's result for each set of arguments so repeated calls are
instant. It helps when a recursive solution has **overlapping subproblems**
(Fibonacci, grid paths, edit distance), turning exponential time into polynomial
time. In Python, use `functools.lru_cache` or `functools.cache`.
</details>

<details>
<summary><b>Q4. Why is raising <code>sys.setrecursionlimit</code> risky?</b></summary>

The limit protects the underlying C stack. Setting it too high lets deep recursion
overflow the real stack, which crashes the interpreter (a segfault) instead of
raising a catchable `RecursionError`.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can identify the base case and recursive case in any recursive function
- [ ] I can explain what the call stack is and why `RecursionError` happens
- [ ] I can write a recursive function for nested lists
- [ ] I can speed up a recursive function with `lru_cache`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and converted one recursion to a loop

---

## 📚 Further reading

- [`functools.lru_cache`](https://docs.python.org/3/library/functools.html#functools.lru_cache)
- [`sys.getrecursionlimit` / `setrecursionlimit`](https://docs.python.org/3/library/sys.html#sys.setrecursionlimit)
- [Guido van Rossum - Tail Recursion Elimination](https://neopythonic.blogspot.com/2009/04/tail-recursion-elimination.html)
- [Python Tutor - visualise the call stack step by step](https://pythontutor.com/)

---

[⬅️ Day 17](../Day-17-Lambda-and-Functional-Tools/README.md) · [🏠 Course Home](../README.md) · [Day 19 ➡️](../Day-19-Modules-and-Packages/README.md)
