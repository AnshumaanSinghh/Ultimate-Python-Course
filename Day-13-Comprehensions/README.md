# Day 13 - Comprehensions

> **Phase 2 - Data Structures & Functions** · ⏱️ ~50 min · Level: 🟡 Beginner → Intermediate

[⬅️ Day 12 - Sets](../Day-12-Sets/README.md) · [🏠 Course Home](../README.md) · [Day 14 - Functions Basics ➡️](../Day-14-Functions-Basics/README.md)

---

## 🎯 What you'll learn today

- What a **comprehension** is: a compact way to build a collection from a loop
- **List** comprehensions: `[expression for item in iterable]`
- **Filtering** with `if`, and transforming with `x if condition else y`
- **Dict** and **set** comprehensions
- **Nested** comprehensions (flattening, grids)
- When a comprehension is *too clever* and a normal loop is better

---

## 📖 Lesson

### 1. From loop to comprehension

You already know the "accumulator" pattern from Day 9:

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)
```

A **list comprehension** says the same thing in one line:

```python
squares = [n * n for n in range(1, 6)]     # [1, 4, 9, 16, 25]
```

Read it left to right as: *"give me `n * n`, for each `n` in `range(1, 6)`"*.

```
[ expression   for item in iterable ]
   n * n       for n    in range(1, 6)
```

More examples:

```python
names = ["ana", "ben", "cara"]
upper = [name.upper() for name in names]        # ['ANA', 'BEN', 'CARA']
lengths = [len(name) for name in names]         # [3, 3, 4]
prices = [float(p) for p in "1.5 2.25 3".split()]   # [1.5, 2.25, 3.0]
```

### 2. Filtering with `if`

Add `if condition` at the **end** to keep only some items:

```python
numbers = [5, 12, 7, 20, 3, 18]
big = [n for n in numbers if n > 10]            # [12, 20, 18]
evens_squared = [n * n for n in numbers if n % 2 == 0]   # [144, 400, 324]
```

### 3. Choosing a value with `if ... else`

To **transform** every item one way or another (rather than drop some), put a
conditional expression at the **front**:

```python
labels = ["even" if n % 2 == 0 else "odd" for n in [1, 2, 3]]   # ['odd', 'even', 'odd']
```

| Position | Syntax | Effect |
|----------|--------|--------|
| At the end | `[x for x in items if cond]` | **Filters**: fewer items come out |
| At the front | `[a if cond else b for x in items]` | **Chooses** a value. The same number of items comes out. |

### 4. Dict comprehensions

Curly braces with `key: value`:

```python
names = ["ana", "ben", "cara"]
name_lengths = {name: len(name) for name in names}   # {'ana': 3, 'ben': 3, 'cara': 4}

prices = {"apple": 0.5, "melon": 3.0, "kiwi": 0.25}
cheap = {item: p for item, p in prices.items() if p < 1}  # {'apple': 0.5, 'kiwi': 0.25}
swapped = {v: k for k, v in {"a": 1, "b": 2}.items()}     # {1: 'a', 2: 'b'}
```

### 5. Set comprehensions

Curly braces with a single expression, and duplicates disappear:

```python
words = ["Hello", "hello", "HELLO", "world"]
unique_lower = {w.lower() for w in words}       # {'hello', 'world'}
```

### 6. Nested comprehensions

Several `for` clauses run **in the same order as nested loops**:

```python
pairs = [(x, y) for x in [1, 2] for y in ["a", "b"]]
# [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]

# Same as:
pairs = []
for x in [1, 2]:
    for y in ["a", "b"]:
        pairs.append((x, y))
```

**Flattening** a list of lists:

```python
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [n for row in matrix for n in row]       # [1, 2, 3, 4, 5, 6]
```

A comprehension **inside** another builds a grid, and it's the correct way to
make independent rows:

```python
grid = [[0 for col in range(3)] for row in range(2)]   # [[0, 0, 0], [0, 0, 0]]
table = [[r * c for c in range(1, 4)] for r in range(1, 4)]   # 3x3 times table
```

### 7. Readability first

Comprehensions are for **building a collection**. Use a regular loop when:

- the logic needs more than one condition or a nested `if/else` chain
- you need `print()`, `break` or other side effects (don't use a comprehension just to call a function)
- it no longer fits comfortably on one or two lines

```python
# 🚫 Too clever
result = [x * 2 if x > 0 else 0 if x == 0 else -x for row in data for x in row if x is not None]

# ✅ Clear
result = []
for row in data:
    for x in row:
        if x is None:
            continue
        if x > 0:
            result.append(x * 2)
        elif x == 0:
            result.append(0)
        else:
            result.append(-x)
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `[x for x in items if x > 0 else 0]` | `SyntaxError` | `if/else` that **chooses** goes at the front: `[x if x > 0 else 0 for x in items]` |
| `(x * 2 for x in items)` expecting a list | You get a *generator object* | Use square brackets, or `list(...)` |
| `{x for x in items}` expecting a dict | It's a **set** | Dicts need `key: value`: `{x: 0 for x in items}` |
| Nested `for` clauses in the wrong order | `NameError` or the wrong result | Write them in the same order as the nested loops |
| `[print(x) for x in items]` | Works, but builds a useless list of `None` | Use a normal `for` loop for side effects |
| One giant 3-line comprehension | Hard to read and debug | Split it into steps or use a loop |

---

## 🧠 Pro Corner

**Comprehensions have their own scope.** The loop variable doesn't leak into the
surrounding code (unlike a `for` loop, and unlike Python 2's list comprehensions):

```python
x = "outer"
squares = [x * x for x in range(3)]
print(x)            # 'outer' - untouched
```

**Under the hood.** Up to Python 3.11, a comprehension compiles to a hidden nested
function (`<listcomp>`) that is created and called on the spot. Python 3.12 **inlines**
comprehensions (PEP 709), removing that call overhead and making them up to ~2x faster.
Either way they beat `for` + `.append()` because they use the dedicated `LIST_APPEND`
opcode instead of looking up and calling the `.append` method on every iteration.
Use `dis.dis` to compare the two.

**Generator expressions** use round brackets and produce items **lazily**, one at a
time, without building a list. They're perfect when the result feeds straight into a
function (Day 27):

```python
total = sum(n * n for n in range(1_000_000))   # no million-item list in memory
any(word.startswith("x") for word in words)    # stops at the first match
```

**The walrus operator `:=` (3.8+)** avoids computing something twice:

```python
results = [y for x in data if (y := expensive(x)) is not None]
```

**Gotcha: late binding in nested lambdas.** `[lambda: i for i in range(3)]` creates
three functions that **all** return `2`, because they look up `i` when called, not
when created (Day 16 explains closures). Fix it with a default argument: `lambda i=i: i`.

**Class-body scope quirk.** Inside a class body, a comprehension can't see other class
variables (except in its first iterable), because class scope isn't visible to nested
scopes.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Cubes | 🟢 |
| 2 | Shout the names | 🟢 |
| 3 | Filter the passing scores | 🟢 |
| 4 | Word lengths dictionary | 🟢 |
| 5 | Pass or fail labels | 🟡 |
| 6 | Unique first letters | 🟡 |
| 7 | Flatten and transpose | 🟡 |
| 8 | Pythagorean triples | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. Why are list comprehensions usually faster than a for loop with <code>append</code>?</b></summary>

The comprehension uses the specialised `LIST_APPEND` bytecode, while the loop has to
look up the `append` attribute and call it as a method on every iteration. From 3.12
comprehensions are also inlined (PEP 709), which removes the hidden function call.
</details>

<details>
<summary><b>Q2. What's the difference between a list comprehension and a generator expression?</b></summary>

`[...]` builds the entire list in memory immediately. `(...)` creates a lazy generator
that yields one item at a time. It uses almost no memory but can only be iterated
**once**.
</details>

<details>
<summary><b>Q3. Where does the <code>if</code> go in a comprehension?</b></summary>

A **filter** `if` goes at the end: `[x for x in xs if x > 0]`. A conditional
**expression** (`a if cond else b`) goes at the front, as part of the value being
produced: `[x if x > 0 else 0 for x in xs]`.
</details>

<details>
<summary><b>Q4. Does the loop variable of a comprehension leak into the enclosing scope?</b></summary>

No, not in Python 3. Comprehensions have their own scope. A regular `for` loop's
variable *does* remain defined after the loop ends.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can turn a `for` + `append` loop into a list comprehension and back
- [ ] I know where the filtering `if` goes and where `if/else` goes
- [ ] I can write dict and set comprehensions
- [ ] I can flatten a list of lists with a nested comprehension
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge and compared a loop vs a comprehension with `dis`

---

## 📚 Further reading

- [Tutorial - List comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [Language reference - Displays for lists, sets and dicts](https://docs.python.org/3/reference/expressions.html#displays-for-lists-sets-and-dictionaries)
- [PEP 709 - Inlined comprehensions](https://peps.python.org/pep-0709/)
- [PEP 572 - Assignment expressions (walrus)](https://peps.python.org/pep-0572/)

---

[⬅️ Day 12](../Day-12-Sets/README.md) · [🏠 Course Home](../README.md) · [Day 14 ➡️](../Day-14-Functions-Basics/README.md)
