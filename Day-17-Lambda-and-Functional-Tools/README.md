# Day 17 - Lambda & Functional Tools

> **Phase 2 - Data Structures & Functions** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 16 - Scope & Closures](../Day-16-Scope-and-Closures/README.md) · [🏠 Course Home](../README.md) · [Day 18 - Recursion ➡️](../Day-18-Recursion/README.md)

---

## 🎯 What you'll learn today

- How to write small anonymous functions with `lambda`
- How to sort anything with `sorted(..., key=...)` and `min()` / `max()` with `key`
- How to transform and filter data with `map()` and `filter()`
- How `functools.reduce` folds a sequence into a single value
- How `functools.partial` pre-fills arguments to make new functions
- How `any()` and `all()` answer yes/no questions about a whole collection
- When a comprehension is the better choice

---

## 📖 Lesson

### 1. `lambda`: a function in one expression

A `lambda` creates a small function without a name. These two are equivalent:

```python
def add(a, b):
    return a + b

add = lambda a, b: a + b     # parameters : expression (no 'return' keyword)

print(add(2, 3))             # 5
```

Rules: a lambda holds **one expression** (no statements like `if:` blocks, loops or
assignments) and returns its value automatically. A conditional *expression* is fine:

```python
sign = lambda n: "positive" if n > 0 else "zero or negative"
```

> 💡 PEP 8 says don't assign lambdas to names. If it deserves a name, use `def`.
> Lambdas shine as **throwaway arguments** to other functions, as you'll see next.

### 2. Sorting with `key`

`sorted()` returns a new sorted list. The `key` argument is a function applied to
each item. Python sorts by **what the key returns**:

```python
words = ["banana", "Kiwi", "apple", "cherry"]
print(sorted(words))                         # ['Kiwi', 'apple', 'banana', 'cherry'] (uppercase first!)
print(sorted(words, key=str.lower))          # ['apple', 'banana', 'cherry', 'Kiwi']
print(sorted(words, key=len))                # ['Kiwi', 'apple', 'banana', 'cherry']
print(sorted(words, key=len, reverse=True))  # ['banana', 'cherry', 'apple', 'Kiwi']

students = [("Ana", 88), ("Ben", 95), ("Cy", 72)]
print(sorted(students, key=lambda s: s[1]))  # sort by score
print(max(students, key=lambda s: s[1]))     # ('Ben', 95)
```

`list.sort(key=...)` does the same but sorts the list **in place** and returns `None`.

### 3. `map()`: transform every item

`map(function, iterable)` applies the function to each item. It returns a lazy
**map object**, so wrap it in `list()` to see the results:

```python
prices = [10, 20, 30]
with_tax = list(map(lambda p: p * 1.1, prices))   # [11.0, 22.0, 33.0]
as_text = list(map(str, prices))                  # ['10', '20', '30']
totals = list(map(lambda a, b: a + b, [1, 2], [10, 20]))   # [11, 22] (several iterables)
```

### 4. `filter()`: keep only some items

`filter(function, iterable)` keeps the items for which the function returns
something truthy:

```python
numbers = [5, 12, 7, 20, 3]
big = list(filter(lambda n: n > 6, numbers))      # [12, 7, 20]
names = ["Ana", "", "Ben", ""]
print(list(filter(None, names)))                  # ['Ana', 'Ben'] (None = "keep truthy items")
```

### 5. Comprehensions vs `map` / `filter`

Anything `map`/`filter` can do, a comprehension (Day 13) can do too, often more readably:

```python
[p * 1.1 for p in prices]           # instead of map(lambda p: p * 1.1, prices)
[n for n in numbers if n > 6]       # instead of filter(lambda n: n > 6, numbers)
```

Rule of thumb: use `map` when you already have a named function (`map(str, items)`).
Use a comprehension when you'd need a `lambda`.

### 6. `functools.reduce`: fold a list into one value

`reduce(function, iterable, initial)` combines items pairwise from left to right:

```python
from functools import reduce

numbers = [1, 2, 3, 4]
product = reduce(lambda acc, n: acc * n, numbers, 1)
# step by step: ((((1 * 1) * 2) * 3) * 4) = 24
```

Always pass an **initial value**. Without it, `reduce` on an empty list raises
`TypeError`. For common cases prefer the built-ins: `sum()`, `max()`, `min()`,
`math.prod()`, `"".join()`.

### 7. `functools.partial`: pre-fill arguments

`partial` creates a new function with some arguments already filled in:

```python
from functools import partial

def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
print(square(7))                          # 49

to_int_from_binary = partial(int, base=2)
print(to_int_from_binary("1010"))         # 10
```

### 8. `any()` and `all()`

```python
scores = [72, 88, 95]
print(any(s > 90 for s in scores))    # True  - at least one is over 90
print(all(s >= 70 for s in scores))   # True  - every one is at least 70
print(any([]), all([]))               # False True (the empty-collection rule)
```

Both **short-circuit**: they stop as soon as the answer is known.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `print(map(str, nums))` | Prints `<map object at 0x...>` | Wrap in `list(...)` or loop over it. |
| Reusing a `map`/`filter` result twice | Second loop is empty: iterators are used up after one pass | Convert to a list once: `items = list(map(...))`. |
| `nums = nums.sort()` | `nums` becomes `None` | Use `nums.sort()` alone, or `nums = sorted(nums)`. |
| `sorted(words, key=len())` | `TypeError: len() takes exactly one argument` | Pass the function, don't call it: `key=len`. |
| `lambda x: return x * 2` | `SyntaxError` | Lambdas have no `return`: `lambda x: x * 2`. |
| `reduce(f, [])` with no initial value | `TypeError: reduce() of empty iterable with no initial value` | Always give an initial value as the third argument. |
| Huge multi-line lambdas | Unreadable, untestable code | Use a named `def` function. |

---

## 🧠 Pro Corner

**Sorting is stable, and that unlocks multi-key sorts.** Python's sort (Timsort, and
since 3.11 a Powersort-based merge policy) is **stable**: equal items keep their
original order. So you can sort by a secondary key first, then by the primary key.
Or return a tuple from `key`:

```python
# Highest score first, then name alphabetically for ties:
sorted(students, key=lambda s: (-s[1], s[0]))
```

The key function is called **once per item** (decorate-sort-undecorate), not once per
comparison, so an expensive key is still O(n) calls. Need an old-style comparison
function? Use `functools.cmp_to_key`.

**`operator` beats lambda for simple keys.** `operator.itemgetter(1)`,
`attrgetter("name")` and `methodcaller("lower")` are implemented in C, can fetch
several fields at once (`itemgetter(1, 0)` returns a tuple), and pickle cleanly,
which lambdas don't. `operator.add` and `operator.mul` pair nicely with `reduce`.

**Laziness.** `map` and `filter` return iterators: they compute items on demand and
hold almost no memory, so `sum(map(int, huge_file))` never builds a list. The same
laziness means they can only be consumed once (Day 27 covers iterators in depth).

**Performance.** `map(str, items)` with a C built-in is often slightly faster than a
comprehension. `map(lambda ...)` is usually *slower* than the equivalent
comprehension because of the per-item Python function call. Measure with `timeit`
before you optimise (Day 49).

**`functools.singledispatch`** turns a function into a generic function that picks
an implementation based on the **type of the first argument**:

```python
from functools import singledispatch

@singledispatch
def describe(value):
    return f"something: {value!r}"

@describe.register
def _(value: int):
    return f"an integer: {value}"

@describe.register
def _(value: list):
    return f"a list of {len(value)} items"
```

(The `@` decorator syntax is explained on Day 28.)

**`partial` vs lambda.** `partial` objects expose `.func`, `.args` and `.keywords`
for introspection, bind values *immediately* (no late-binding trap from Day 16), and
have a readable `repr`. Python 3.14 even adds a placeholder (`functools.Placeholder`)
for skipping positional arguments.

**Lambdas are real functions.** `type(lambda: 0)` is `function` and its `__name__` is
`'<lambda>'`, which is why tracebacks from lambdas are harder to read. Another reason
to name important functions.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Sort words by length (`sort_by_length`) | 🟢 |
| 2 | Celsius to Fahrenheit with `map` | 🟢 |
| 3 | Keep the even numbers with `filter` | 🟢 |
| 4 | Top student with `max(key=...)` | 🟢 |
| 5 | Product of a list with `reduce` | 🟡 |
| 6 | Validate passwords with `any` / `all` | 🟡 |
| 7 | Leaderboard: multi-key sort | 🔴 |
| 8 | Compose functions into a pipeline | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What are the limitations of a lambda compared to <code>def</code>?</b></summary>

A lambda is a single expression: no statements (assignments, loops, `try`, `return`),
no docstring, no annotations, and its name is always `<lambda>`, which makes
tracebacks and debugging harder. It's still a regular function object.
</details>

<details>
<summary><b>Q2. What's the difference between <code>sorted()</code> and <code>list.sort()</code>?</b></summary>

`sorted()` accepts any iterable and returns a **new** list. `list.sort()` only works on
lists, sorts **in place**, and returns `None`. Both accept `key` and `reverse`, and
both are stable.
</details>

<details>
<summary><b>Q3. Why does <code>map()</code> return an object instead of a list?</b></summary>

Since Python 3, `map` (and `filter`, `zip`) return **lazy iterators**: they compute
values on demand, which saves memory and lets you work with infinite or huge
streams. The trade-off is they can only be iterated once.
</details>

<details>
<summary><b>Q4. What do <code>any([])</code> and <code>all([])</code> return, and why?</b></summary>

`any([])` is `False` (there is no truthy element). `all([])` is `True` (there is no
falsy element, so the claim "all elements are truthy" is vacuously true).
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can write a lambda and know when to use `def` instead
- [ ] I can sort with `key=` and use `reverse=True`
- [ ] I can use `map`, `filter` and know the equivalent comprehension
- [ ] I can use `reduce` with an initial value and `partial` to pre-fill arguments
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and tried `operator.itemgetter`

---

## 📚 Further reading

- [Sorting HOW TO](https://docs.python.org/3/howto/sorting.html)
- [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html)
- [`functools` module](https://docs.python.org/3/library/functools.html)
- [`operator` module](https://docs.python.org/3/library/operator.html)
- [Built-in functions: `map`, `filter`, `any`, `all`, `sorted`](https://docs.python.org/3/library/functions.html)

---

[⬅️ Day 16](../Day-16-Scope-and-Closures/README.md) · [🏠 Course Home](../README.md) · [Day 18 ➡️](../Day-18-Recursion/README.md)
