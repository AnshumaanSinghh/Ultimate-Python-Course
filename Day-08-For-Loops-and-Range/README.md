# Day 08 - For Loops & Range

> **Phase 1 - Foundations** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 07 - While Loops](../Day-07-While-Loops/README.md) · [🏠 Course Home](../README.md) · [Day 09 - Lists ➡️](../Day-09-Lists/README.md)

---

## 🎯 What you'll learn today

- How a `for` loop walks through every item of a sequence
- How to generate number sequences with `range()`
- How to get positions with `enumerate()` and walk two sequences at once with `zip()`
- **Nested loops** for grids, tables and patterns
- Using `break`, `continue` and `else` with `for`
- Classic loop patterns: count, sum, find, build

---

## 📖 Lesson

### 1. The `for` loop

A `for` loop runs its block **once for every item** in a sequence. A string is a
sequence of characters:

```python
for letter in "Python":
    print(letter)
```

```
P
y
t
h
o
n
```

`letter` is the **loop variable**. On each iteration it refers to the next item.
Unlike `while`, there's no counter to manage and no risk of forgetting to update
it, because the loop ends automatically when the items run out.

### 2. `range()`: sequences of numbers

| Call | Produces | Notes |
|------|----------|-------|
| `range(5)` | 0, 1, 2, 3, 4 | starts at 0, **stops before** 5 |
| `range(1, 6)` | 1, 2, 3, 4, 5 | start, stop |
| `range(0, 20, 5)` | 0, 5, 10, 15 | start, stop, step |
| `range(10, 0, -2)` | 10, 8, 6, 4, 2 | a negative step counts down |

```python
for i in range(1, 6):
    print(i, end=" ")      # 1 2 3 4 5
```

> 💡 `range(n)` runs exactly `n` times. That's the easiest way to "repeat
> something n times": `for _ in range(3): print("Hip hip hooray!")`.
> The `_` name means "I don't need this variable".

### 3. Loop patterns

```python
# Sum (accumulator)
total = 0
for number in range(1, 101):
    total += number            # 5050

# Count matches
text = "banana"
count_a = 0
for ch in text:
    if ch == "a":
        count_a += 1           # 3

# Find the largest
largest = 0
for digit in "4719":
    if int(digit) > largest:
        largest = int(digit)   # 9

# Build a new string
shouted = ""
for ch in "hello":
    shouted += ch.upper() + "!"   # H!E!L!L!O!
```

### 4. `enumerate()`: item **and** position

When you need the index too, don't write `range(len(text))`. Use `enumerate()`:

```python
for index, letter in enumerate("abc"):
    print(index, letter)       # 0 a / 1 b / 2 c

for position, letter in enumerate("abc", start=1):
    print(position, letter)    # 1 a / 2 b / 3 c
```

### 5. `zip()`: two sequences side by side

```python
for a, b in zip("abc", "xyz"):
    print(a + b, end=" ")      # ax by cz
```

`zip()` stops at the **shortest** sequence.

### 6. Nested loops

A loop inside a loop. The inner loop runs completely for **each** iteration of
the outer loop:

```python
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()                    # new line after each row
```

```
1	2	3
2	4	6
3	6	9
```

### 7. `break`, `continue` and `else`

They work exactly like in `while` loops:

```python
for ch in "hello world":
    if ch == " ":
        break                  # stop at the first space
    print(ch, end="")          # hello

for n in range(2, 10):
    if n % 2 == 0:
        continue               # skip even numbers
    print(n, end=" ")          # 3 5 7 9

for ch in "python":
    if ch in "aeiou":
        print("found a vowel:", ch)
        break
else:
    print("no vowels")         # runs only if the loop didn't break
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `range(1, 10)` expecting 1-10 | Stops at 9 | The stop value is **excluded**: `range(1, 11)` |
| `for i in range(len(text)): print(text[i])` | Works, but it's clunky | `for ch in text:` (or `enumerate` if you need `i`) |
| `for i in 10:` | `TypeError: 'int' object is not iterable` | `for i in range(10):` |
| Forgetting the colon or indentation | `SyntaxError` / `IndentationError` | `for x in y:` followed by an indented block |
| `range(10, 0)` expecting a countdown | Produces nothing | Give a negative step: `range(10, 0, -1)` |
| `range(0, 1, 0.1)` | `TypeError` (floats aren't allowed) | Loop over ints and divide: `i / 10` |
| Putting `print()` at the wrong indent level in nested loops | Output on the wrong lines | The inner-loop body is indented twice |

---

## 🧠 Pro Corner

**`for` works on any iterable.** Under the hood, `for x in obj:` calls `iter(obj)`
to get an **iterator**, then calls `next()` on it until `StopIteration` is raised.
Strings, ranges, lists, dicts, files and generators all speak this protocol. You
will implement it yourself on Day 27. In bytecode it's `GET_ITER` followed by a
`FOR_ITER` loop.

**`range` is lazy and smart.** It doesn't store its numbers. It computes them on
demand, so `range(10**12)` uses ~48 bytes. It also supports `len()`, indexing,
slicing and **O(1) membership** (`10**11 in range(10**12)` is instant) because it
does arithmetic instead of scanning.

**`zip(strict=True)`** (3.10+) raises `ValueError` if the inputs have different
lengths instead of silently truncating. Use it whenever unequal lengths would be a
bug. `itertools.zip_longest` pads the shorter one instead.

**Prefer the iteration helpers.** `enumerate`, `zip`, `reversed`, `sorted`,
`itertools.product` (nested loops flattened), `itertools.chain` (one loop over
several sequences) and `itertools.islice` are all implemented in C. They're
faster and clearer than index arithmetic.

**The loop variable survives the loop.** After `for i in range(3): pass`, `i` is
still `2`. (If the iterable was empty, `i` is never assigned at all.)
Comprehensions (Day 13) have their own scope and don't leak.

**Don't modify a collection while iterating over it.** Removing items from a list
you're looping over skips elements, and changing a dict's size mid-loop raises
`RuntimeError`. Loop over a copy (`for x in items[:]`) or build a new collection
(Days 9 and 13).

**Performance:** the fastest loop is the one you don't write. `sum(range(1, n+1))`,
`"".join(...)`, `str.count()` and other built-ins run their loops in C. Reach for
them first, and write explicit loops when the logic needs it.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Sum of even numbers | 🟢 |
| 2 | Count the vowels | 🟢 |
| 3 | Times-table row | 🟢 |
| 4 | Star triangle (nested loops) | 🟢 |
| 5 | Numbered letters with `enumerate` | 🟡 |
| 6 | Interleave two words with `zip` | 🟡 |
| 7 | FizzBuzz | 🟡 |
| 8 | First unique character (`for`...`else`) | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What does <code>range(2, 20, 3)</code> produce, and how much memory does it use?</b></summary>

2, 5, 8, 11, 14, 17. A `range` object stores only start, stop and step, so it
uses the same small amount of memory regardless of length. Numbers are computed
when needed.
</details>

<details>
<summary><b>Q2. Why prefer <code>enumerate(seq)</code> over <code>range(len(seq))</code>?</b></summary>

It's more readable, it works with any iterable (not only sequences that support
`len()` and indexing), it avoids off-by-one errors, and it gives you the item
directly instead of making you index again.
</details>

<details>
<summary><b>Q3. What happens when you <code>zip()</code> sequences of different lengths?</b></summary>

By default it stops at the shortest one, and extra items are silently ignored.
`zip(a, b, strict=True)` (3.10+) raises `ValueError` instead.
`itertools.zip_longest` pads with a fill value.
</details>

<details>
<summary><b>Q4. How does a <code>for</code> loop work internally?</b></summary>

It calls `iter()` on the iterable to get an iterator, then repeatedly calls
`next()` on it and binds the result to the loop variable. When `next()` raises
`StopIteration`, the loop ends and the `else` block runs if there was no `break`.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can loop over a string and over a `range()`
- [ ] I can predict exactly which numbers `range(start, stop, step)` produces
- [ ] I can use `enumerate()` and `zip()`
- [ ] I can write nested loops to print a grid or pattern
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can explain the iterator protocol and why `range` membership is O(1)

---

## 📚 Further reading

- [`for` statements (tutorial)](https://docs.python.org/3/tutorial/controlflow.html#for-statements)
- [The `range()` function](https://docs.python.org/3/library/stdtypes.html#ranges)
- [`enumerate()`](https://docs.python.org/3/library/functions.html#enumerate) · [`zip()`](https://docs.python.org/3/library/functions.html#zip)
- [`itertools`: functions creating iterators for efficient looping](https://docs.python.org/3/library/itertools.html)
- [PEP 618 - `zip(strict=True)`](https://peps.python.org/pep-0618/)

---

[⬅️ Day 07](../Day-07-While-Loops/README.md) · [🏠 Course Home](../README.md) · [Day 09 ➡️](../Day-09-Lists/README.md)
