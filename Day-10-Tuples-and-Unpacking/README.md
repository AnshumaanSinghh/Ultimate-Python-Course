# Day 10 - Tuples & Unpacking

> **Phase 1 - Foundations** · ⏱️ ~45 min · Level: 🟢 Beginner

[⬅️ Day 09 - Lists](../Day-09-Lists/README.md) · [🏠 Course Home](../README.md) · [Day 11 - Dictionaries ➡️](../Day-11-Dictionaries/README.md)

---

## 🎯 What you'll learn today

- What a **tuple** is and how it differs from a list
- Why **immutability** is a feature, not a limitation
- **Packing** and **unpacking** values in one line
- **Star expressions** (`first, *rest = ...`) to grab "everything else"
- The famous one-line **swap**: `a, b = b, a`
- Unpacking in `for` loops with `enumerate()` and `zip()`
- When to choose a tuple and when to choose a list

---

## 📖 Lesson

### 1. Creating tuples

A **tuple** is an ordered collection, like a list, but written with **parentheses**
and **impossible to change** after it's created.

```python
point = (3, 4)
rgb = (255, 128, 0)
person = ("Ana", 28, "Lisbon")
empty = ()
single = (5,)          # a ONE-item tuple needs a trailing comma!
not_a_tuple = (5)      # this is just the number 5 in brackets
print(type(single), type(not_a_tuple))   # <class 'tuple'> <class 'int'>
```

It's actually the **comma** that makes a tuple. The parentheses are often optional:

```python
coords = 10, 20        # also a tuple: (10, 20)
```

### 2. Reading tuples

Indexing, slicing, `len()`, `in`, `count()` and `index()` all work exactly like lists:

```python
person = ("Ana", 28, "Lisbon")
print(person[0])       # Ana
print(person[-1])      # Lisbon
print(person[:2])      # ('Ana', 28)
print(len(person))     # 3
print(28 in person)    # True
```

### 3. Tuples are immutable

```python
point = (3, 4)
# point[0] = 10        # TypeError: 'tuple' object does not support item assignment
# point.append(5)      # AttributeError: 'tuple' object has no attribute 'append'
point = (10, 4)        # you CAN point the name at a brand-new tuple
```

Why would you *want* something you can't change?

- **Safety:** data that shouldn't change (coordinates, RGB colours, dates) can't change by accident.
- **Meaning:** a tuple says "this is one record with a fixed shape".
- **Dictionary keys:** tuples can be dictionary keys and set items. Lists can't (Days 11-12).
- **Speed and size:** tuples are slightly smaller and faster to create than lists.

### 4. Packing and unpacking

**Packing** puts several values into one tuple. **Unpacking** pulls them out into
separate variables in one line:

```python
person = ("Ana", 28, "Lisbon")     # packing
name, age, city = person           # unpacking
print(name, age, city)             # Ana 28 Lisbon
```

The number of variables must match the number of items:

```python
# a, b = (1, 2, 3)   # ValueError: too many values to unpack (expected 2)
```

Unpacking works with **any** iterable, including lists and strings:

```python
first, second = [10, 20]
x, y, z = "abc"
```

### 5. Star expressions: "and the rest"

Put `*` before **one** variable to collect any number of leftover items into a **list**:

```python
scores = [99, 87, 75, 60, 42]
best, *others = scores        # best = 99, others = [87, 75, 60, 42]
*others, worst = scores       # worst = 42
first, *middle, last = scores # middle = [87, 75, 60]
```

Use `_` as a name for values you don't care about:

```python
name, _, city = ("Ana", 28, "Lisbon")
```

### 6. The one-line swap

```python
a, b = 1, 2
a, b = b, a          # the right side is packed into (2, 1) first, then unpacked
print(a, b)          # 2 1
```

No temporary variable needed!

### 7. Unpacking in loops

```python
students = [("Ana", 90), ("Ben", 82), ("Cara", 95)]
for name, score in students:          # each tuple is unpacked on the fly
    print(f"{name}: {score}")

for i, (name, score) in enumerate(students, start=1):   # nested unpacking
    print(i, name, score)

names = ["Ana", "Ben"]
ages = [28, 34]
for name, age in zip(names, ages):    # zip produces tuples
    print(name, age)
```

### 8. Tuple vs list: which should I use?

| Use a **tuple** when... | Use a **list** when... |
|-------------------------|------------------------|
| The data is a fixed **record**: `(name, age, city)` | You have a **collection** of similar items: `[score1, score2, ...]` |
| The values shouldn't change | You'll add, remove or sort items |
| You need a dictionary key or set item | You need methods like `append` and `sort` |
| You return several values from a function (Day 14) | The length varies |

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `single = (5)` | It's just the int `5` | Add a comma: `(5,)` |
| `point[0] = 10` | `TypeError` because tuples are immutable | Make a new tuple: `point = (10, point[1])` |
| `a, b = (1, 2, 3)` | `ValueError: too many values to unpack` | Match the count, or use `a, *b = ...` |
| `*a, *b = items` | `SyntaxError: multiple starred expressions` | Only **one** `*` per unpacking |
| Expecting `first, *rest = (1, 2, 3)` to give a tuple `rest` | `rest` is a **list** `[2, 3]` | That's by design. Convert with `tuple(rest)` if needed. |
| Thinking a tuple's contents can never change | A list *inside* a tuple can still be changed | Immutability is shallow (see the Pro Corner) |

---

## 🧠 Pro Corner

**Immutability is shallow.** A tuple holds *references*. The references can't change,
but a mutable object they point to can:

```python
t = (1, [2, 3])
t[1].append(4)      # allowed: we're changing the list, not the tuple
print(t)            # (1, [2, 3, 4])
```

That's also why such a tuple **isn't hashable**: `hash((1, [2]))` raises `TypeError`.
A tuple is hashable only if **all** its items are.

**The `+=` puzzle** (a classic interview question):

```python
t = (1, [2, 3])
try:
    t[1] += [4]
except TypeError as e:
    print(e)        # 'tuple' object does not support item assignment
print(t)            # (1, [2, 3, 4])  <- the list WAS changed anyway!
```

`t[1] += [4]` runs as two steps: `list.__iadd__` extends the list in place (this
succeeds), then Python tries `t[1] = result` (this fails).

**Size and speed.** Tuples have a fixed size, so CPython allocates exactly enough room
(no over-allocation like lists). It also keeps free lists of small tuples for reuse, and
the compiler **constant-folds** literal tuples into a single constant:

```python
import dis
dis.dis("x = (1, 2, 3)")   # LOAD_CONST (1, 2, 3)  - built once at compile time
dis.dis("x = [1, 2, 3]")   # BUILD_LIST ...        - built every time it runs
```

**Named tuples** give tuple fields readable names with zero memory overhead per
instance (preview of Day 26):

```python
from collections import namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p.x, p.y, p[0])      # 3 4 3 - still a tuple underneath
x, y = p                   # unpacking still works
```

For new code, `typing.NamedTuple` and `@dataclass(frozen=True)` (Day 37) are
popular alternatives.

**Extended unpacking works anywhere an assignment target is allowed,** including
`for` loops (`for first, *rest in rows:`) and nested patterns
(`(a, b), c = (1, 2), 3`). Inside list and tuple literals, `*` also *spreads*
iterables: `[*range(3), *"ab"]` gives `[0, 1, 2, 'a', 'b']`.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Make some tuples | 🟢 |
| 2 | Unpack a record | 🟢 |
| 3 | Swap without a temp variable | 🟢 |
| 4 | First and the rest | 🟢 |
| 5 | Loop and unpack | 🟡 |
| 6 | "Change" an immutable tuple | 🟡 |
| 7 | Head, middle and tail | 🟡 |
| 8 | Closest point to the origin | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the difference between a list and a tuple?</b></summary>

Both are ordered sequences. Lists are **mutable** (you can add, remove and change
items) and have methods like `append` and `sort`. Tuples are **immutable**. That makes
them hashable (if their contents are), slightly smaller, and a good fit for fixed
records and dictionary keys.
</details>

<details>
<summary><b>Q2. How do you create a tuple with one element?</b></summary>

With a trailing comma: `(5,)` or just `5,`. `(5)` is only the integer 5 in parentheses.
The comma, not the parentheses, creates a tuple.
</details>

<details>
<summary><b>Q3. How does <code>a, b = b, a</code> work?</b></summary>

The right-hand side is evaluated first and packed into a tuple `(b, a)`. That tuple is
then unpacked into the targets on the left. CPython optimises small swaps into stack
operations (`SWAP`/`ROT_TWO`), so no tuple is actually built.
</details>

<details>
<summary><b>Q4. Can a tuple ever change?</b></summary>

The tuple itself can't: which objects it references is fixed. If it contains a mutable
object such as a list, that object can still be modified, so the tuple's *value*
appears to change. Such a tuple is also unhashable.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can create tuples, including a one-item tuple
- [ ] I can unpack a tuple into variables and swap two variables in one line
- [ ] I can use `*rest` to collect leftover items
- [ ] I can explain when to use a tuple instead of a list
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge and understand the `t[1] += [4]` puzzle

---

## 📚 Further reading

- [Tutorial - Tuples and sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)
- [Sequence types - tuple](https://docs.python.org/3/library/stdtypes.html#tuples)
- [PEP 3132 - Extended iterable unpacking](https://peps.python.org/pep-3132/)
- [`collections.namedtuple`](https://docs.python.org/3/library/collections.html#collections.namedtuple)
- [FAQ - Why are there separate tuple and list types?](https://docs.python.org/3/faq/design.html#why-are-there-separate-tuple-and-list-data-types)

---

[⬅️ Day 09](../Day-09-Lists/README.md) · [🏠 Course Home](../README.md) · [Day 11 ➡️](../Day-11-Dictionaries/README.md)
