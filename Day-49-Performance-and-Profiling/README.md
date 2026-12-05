# Day 49 - Performance & Profiling

> **Phase 6 - Applied Python & Capstone** · ⏱️ ~75 min · Level: 🔴 Advanced

[⬅️ Day 48 - Automation & CLI Tools](../Day-48-Automation-and-CLI-Tools/README.md) · [🏠 Course Home](../README.md) · [Day 50 - Capstone: Task Manager ➡️](../Day-50-Capstone-Task-Manager/README.md)

---

## 🎯 What you'll learn today

- Why you should **measure before optimising**, and how (`time.perf_counter`, `timeit`)
- What **Big-O** notation means in everyday code
- How to **choose the right data structure** (list, set, dict, deque)
- Fast idioms: `str.join`, built-ins, comprehensions, local names
- How to **cache** results with `functools.lru_cache`
- How to save memory with generators and `__slots__` (measured with `tracemalloc`)
- How to find the real bottleneck with **`cProfile`** and `pstats`

---

## 📖 Lesson

### 1. Measure first

> *"Premature optimization is the root of all evil."* (Donald Knuth)

Programmers are famously bad at guessing what's slow. The workflow is:
**make it work → make it right → measure → make it fast** (only the part that matters).

```python
import time, timeit

start = time.perf_counter()               # a precise stopwatch
do_something()
print(time.perf_counter() - start, "seconds")

# timeit runs a small snippet many times for a reliable number
timeit.timeit("sorted(data)", setup="data = list(range(1000))", number=1000)
```

```bash
python -m timeit "sorted(range(1000))"     # the same, from the terminal
```

### 2. Big-O: how cost grows with size

Big-O describes how the running time grows as the input size `n` grows:

| Big-O | Name | Example | 10× more data → |
|-------|------|---------|-----------------|
| O(1) | constant | `x in my_set`, `my_dict[key]` | same time |
| O(log n) | logarithmic | binary search (`bisect`) | a tiny bit more |
| O(n) | linear | `x in my_list`, `sum(my_list)` | 10× longer |
| O(n log n) | linearithmic | `sorted(my_list)` | ~13× longer |
| O(n²) | quadratic | nested loop over the same list | **100×** longer |

The classic trap is `in` on a list **inside a loop**: O(n) × n = O(n²).

```python
# O(n^2): slow for big lists
duplicates = [x for x in list_a if x in list_b]

# O(n): build a set once, then each lookup is O(1)
b = set(list_b)
duplicates = [x for x in list_a if x in b]
```

### 3. Choose the right data structure

| Need | Use | Why |
|------|-----|-----|
| Ordered items, access by position | `list` | O(1) index and append |
| Fast "have I seen this?" | `set` | O(1) membership |
| Look up by key | `dict` | O(1) get/set |
| Queue (add at one end, remove at the other) | `collections.deque` | O(1) at both ends (`list.pop(0)` is O(n)) |
| Counting things | `collections.Counter` | written in C, one line |
| Always get the smallest item | `heapq` | O(log n) push/pop |

### 4. Fast idioms

```python
",".join(parts)                 # not  s += part  in a loop
total = sum(numbers)            # not  a manual for-loop
squares = [x * x for x in xs]   # comprehensions beat for + append
if key in my_dict: ...          # not  key in my_dict.keys()  (same, but noisier)
```

### 5. Caching

If a function is called again and again with the same arguments, remember the results:

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

fib(100)            # instant; without the cache it would never finish
fib.cache_info()    # hits, misses, size
```

### 6. Memory: generators and `__slots__`

```python
squares = [x * x for x in range(10_000_000)]   # stores 10 million numbers (~400 MB)
squares = (x * x for x in range(10_000_000))   # a generator: ~200 bytes, values made on demand
total = sum(squares)
```

`__slots__ = ("x", "y")` in a class removes the per-object `__dict__`, which saves
memory when you create millions of small objects.

### 7. Profiling: find the real bottleneck

```bash
python -m cProfile -s tottime my_script.py
```

```python
import cProfile, pstats
cProfile.run("main()", "profile.out")
pstats.Stats("profile.out").sort_stats("cumtime").print_stats(10)
```

- **ncalls**: how many times the function was called
- **tottime**: time spent inside the function itself
- **cumtime**: time including everything it called

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Optimising without measuring | Hours spent on code that was never slow | Profile first, then fix the top item |
| `x in big_list` inside a loop | O(n²): fine for 100 items, minutes for 100,000 | Convert to a `set` once |
| `list.pop(0)` / `list.insert(0, x)` for queues | Each call shifts every element | `collections.deque` |
| Building strings with `+=` in a loop | Can be quadratic | `"".join(pieces)` |
| Timing with one run of `time.time()` | Noisy, misleading numbers | `timeit` with repeats; take the minimum |
| `lru_cache` on a function with list arguments | `TypeError: unhashable type: 'list'` | Pass tuples, or cache on a hashable key |
| `lru_cache` on a method | The cache keeps every `self` alive (memory leak) | `functools.cached_property`, or cache at module level |
| Loading a whole huge file with `.read()` | Memory explodes | Iterate line by line / in chunks |

---

## 🧠 Pro Corner

**Why local variables are faster.** Inside a function, local names compile to
`LOAD_FAST` (an array index). Globals and built-ins compile to `LOAD_GLOBAL` (dictionary
lookups, though 3.11+ caches them). Attribute access (`obj.method`) is a lookup each time.
In very hot loops, binding `append = result.append` before the loop still helps.
Check with `dis.dis(func)`.

**The specialising interpreter.** Python 3.11 (PEP 659) rewrites hot bytecode into
specialised versions (e.g. `BINARY_OP_ADD_INT`), making typical code 10-60% faster than
3.10. 3.13 adds an experimental JIT. Upgrading Python is often the cheapest optimisation.

**Measuring properly.** `timeit` disables garbage collection during timing by default.
Use `timeit.repeat` and take the **minimum** (the noise only ever adds time). For
statistically solid benchmarks use `pyperf`. For line-by-line timing, `line_profiler`.
For low-overhead profiling of running programs, sampling profilers like `py-spy` and
`scalene`. Python 3.12+ also supports the Linux `perf` profiler (`-X perf`).

**Memory tools.** `sys.getsizeof` measures only the container, not what it points to.
`tracemalloc` tracks real allocations by line: `tracemalloc.take_snapshot()` and compare
snapshots to find leaks.

**When pure Python is too slow:**

1. A better **algorithm** or data structure (by far the biggest win).
2. Push loops into C: built-ins, `itertools`, `collections`, and **NumPy** for numbers.
3. Caching and avoiding repeated work (I/O especially).
4. Concurrency: threads/asyncio for I/O, processes for CPU (Days 44-45).
5. Compile: Cython, mypyc, or run under PyPy. Rewrite the hot spot in Rust (PyO3) or C.

**Amortised costs.** `list.append` is O(1) *amortised*: the list over-allocates, so
occasional resizes are spread across many appends. `dict` and `set` are O(1) on average
but O(n) in pathological hash-collision cases. That's why Python randomises string
hashes (`PYTHONHASHSEED`).

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

The checks test **results** and use inputs big enough that slow (O(n²)) solutions time
out, so there are no flaky timing comparisons.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Time a function | 🟢 |
| 2 | Fast common elements with a set | 🟢 |
| 3 | Build a CSV line with `join` | 🟢 |
| 4 | A fast queue with `deque` | 🟢 |
| 5 | Memoise an expensive function | 🟡 |
| 6 | Sum without building a list | 🟡 |
| 7 | Find the first duplicate in O(n) | 🔴 |
| 8 | Profile and report the hot spot | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the time complexity of <code>x in</code> for a list, a set and a dict?</b></summary>

List: O(n), a linear scan. Set and dict: O(1) on average, a hash lookup (O(n) worst
case with many collisions). That's why converting a list to a set before repeated
membership tests is a classic optimisation.
</details>

<details>
<summary><b>Q2. How would you find out why a Python program is slow?</b></summary>

Reproduce it with realistic data, then profile: `python -m cProfile -s cumtime app.py`
(or a sampling profiler like `py-spy` for production). Look at the functions with the
highest `tottime`/`cumtime`, form a hypothesis, fix the hot spot (usually an algorithm,
an N+1 query or repeated I/O), and measure again with `timeit` to confirm.
</details>

<details>
<summary><b>Q3. When does <code>lru_cache</code> help, and what are its pitfalls?</b></summary>

It helps for pure functions called repeatedly with the same hashable arguments
(recursion with overlapping subproblems, expensive lookups). Pitfalls: arguments must be
hashable, results must not depend on outside state, unbounded caches
(`maxsize=None`) can grow forever, and on methods it keeps instances alive.
</details>

<details>
<summary><b>Q4. What does <code>__slots__</code> do?</b></summary>

It declares a fixed set of attributes, so instances store them in a compact array instead
of a per-instance `__dict__`. This saves memory (often 30-50% for small objects) and
speeds up attribute access slightly, at the cost of not being able to add new attributes
dynamically.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can time code with `perf_counter` and `timeit`
- [ ] I can explain O(1), O(n) and O(n²) with examples
- [ ] I know when to use a set, a dict or a deque instead of a list
- [ ] I can cache with `lru_cache` and profile with `cProfile`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved both 🔴 challenges

---

## 📚 Further reading

- [`timeit` - measure execution time](https://docs.python.org/3/library/timeit.html)
- [The Python profilers (`cProfile`, `pstats`)](https://docs.python.org/3/library/profile.html)
- [`tracemalloc` - trace memory allocations](https://docs.python.org/3/library/tracemalloc.html)
- [`functools.lru_cache`](https://docs.python.org/3/library/functools.html#functools.lru_cache)
- [Python Wiki - TimeComplexity](https://wiki.python.org/moin/TimeComplexity)
- [PEP 659 - Specializing adaptive interpreter](https://peps.python.org/pep-0659/)

---

[⬅️ Day 48](../Day-48-Automation-and-CLI-Tools/README.md) · [🏠 Course Home](../README.md) · [Day 50 ➡️](../Day-50-Capstone-Task-Manager/README.md)
