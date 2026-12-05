# Day 12 - Sets

> **Phase 2 - Data Structures & Functions** · ⏱️ ~45 min · Level: 🟢 Beginner

[⬅️ Day 11 - Dictionaries](../Day-11-Dictionaries/README.md) · [🏠 Course Home](../README.md) · [Day 13 - Comprehensions ➡️](../Day-13-Comprehensions/README.md)

---

## 🎯 What you'll learn today

- What a **set** is: an unordered collection of **unique** values
- How to remove duplicates in one step
- Adding and removing items: `add`, `update`, `remove`, `discard`, `pop`
- **Set operations**: union `|`, intersection `&`, difference `-`, symmetric difference `^`
- Subset, superset and disjoint tests
- Why `x in my_set` is dramatically faster than `x in my_list`
- `frozenset`: the immutable set you can use as a dictionary key

---

## 📖 Lesson

### 1. Creating sets

A **set** is like a bag of items where **every item appears at most once** and
there is **no order**.

```python
colors = {"red", "green", "blue"}
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)              # {1, 2, 3} - duplicates vanish automatically
empty = set()               # an EMPTY set - {} would make an empty dict!
letters = set("hello")      # {'h', 'e', 'l', 'o'} (order may vary)
```

Sets have **no indexes**. `colors[0]` raises `TypeError: 'set' object is not subscriptable`.

### 2. Removing duplicates

The most common everyday use:

```python
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique = set(emails)               # {'a@x.com', 'b@x.com'}
print(len(unique))                 # 2 unique emails
unique_list = sorted(unique)       # back to a (sorted) list if you need order
```

### 3. Adding and removing

```python
tags = {"python"}
tags.add("code")              # add one item
tags.add("python")            # already there, so nothing happens (no error)
tags.update(["web", "api"])   # add many items
tags.remove("web")            # KeyError if missing!
tags.discard("nope")          # no error if missing - usually the safer choice
item = tags.pop()             # remove and return an ARBITRARY item
tags.clear()
```

### 4. Set operations

Picture two overlapping circles (a Venn diagram):

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a | b      # union:                {1, 2, 3, 4, 5, 6}  in a OR b
a & b      # intersection:         {3, 4}              in BOTH
a - b      # difference:           {1, 2}              in a but NOT b
a ^ b      # symmetric difference: {1, 2, 5, 6}        in exactly ONE
```

Each operator has a method version that accepts **any** iterable:
`a.union([5, 6])`, `a.intersection(...)`, `a.difference(...)`,
`a.symmetric_difference(...)`. There are also in-place versions: `a |= b`,
`a &= b`, `a -= b`, `a ^= b`.

### 5. Comparing sets

```python
small = {1, 2}
big = {1, 2, 3}
small <= big                  # True:  subset   (small.issubset(big))
big >= small                  # True:  superset (big.issuperset(small))
small < big                   # True:  PROPER subset (smaller and contained)
{1, 2}.isdisjoint({3, 4})     # True:  no items in common
{1, 2} == {2, 1}              # True:  order never matters
```

### 6. Fast membership tests

Checking `x in some_list` looks at items **one by one**. Checking `x in some_set`
jumps straight to the answer using a **hash**, just like dictionary keys. For big
collections that you search often, convert to a set first:

```python
banned = {"spam", "scam", "fake"}       # lookups are O(1)
for word in ["hello", "spam", "world"]:
    if word in banned:
        print("Blocked:", word)
```

### 7. What can go in a set?

Only **hashable** (immutable) values: numbers, strings, tuples of hashables,
`frozenset`. Lists, dicts and sets can't be set items:

```python
ok = {(1, 2), "text", 42}
# bad = {[1, 2]}              # TypeError: unhashable type: 'list'
```

### 8. `frozenset`

A `frozenset` is an **immutable** set. Because it can't change, it's hashable,
so it can be a dictionary key or live inside another set:

```python
pair = frozenset({"Ana", "Ben"})
meetings = {pair: "Tuesday"}
print(meetings[frozenset({"Ben", "Ana"})])   # Tuesday - order doesn't matter
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `empty = {}` | Creates an empty **dict** | `empty = set()` |
| `my_set[0]` | `TypeError: 'set' object is not subscriptable` | Sets have no order. Use `sorted(my_set)[0]` or a list. |
| `s.remove(x)` when `x` is missing | `KeyError` | `s.discard(x)` |
| `set("hello world")` expecting words | You get a set of **characters** | `set("hello world".split())` |
| Relying on the order a set prints in | Order can change between runs and versions | Use `sorted(s)` when order matters |
| `{[1, 2], [3]}` | `TypeError: unhashable type: 'list'` | Use tuples: `{(1, 2), (3,)}` |
| `list(set(items))` to dedupe **and keep order** | Order is lost | `list(dict.fromkeys(items))` |

---

## 🧠 Pro Corner

**Sets are hash tables without values.** They use the same hashing machinery as dict
keys, so `add`, `discard` and `in` are **O(1) on average**. Operation costs:

| Operation | Average cost |
|-----------|--------------|
| `x in s`, `s.add(x)`, `s.discard(x)` | O(1) |
| `a \| b` | O(len(a) + len(b)) |
| `a & b` | O(min(len(a), len(b))): CPython iterates over the smaller set |
| `a - b` | O(len(a)) |
| `a <= b` | O(len(a)) |

**Why small ints *look* sorted.** `hash(n) == n` for small ints, so `{3, 1, 2}` usually
prints as `{1, 2, 3}`. That's an accident of the implementation, not a guarantee.
String hashes are randomised per process (`PYTHONHASHSEED`), so a set of strings can
print in a different order every run.

**Memory trade-off.** Sets keep their table no more than ~60% full to keep probe
chains short, so they use noticeably more memory than a list of the same items
(compare with `sys.getsizeof`). Speed costs space.

**Operators vs methods.** Operators require both sides to be sets (`{1} | [2]` raises
`TypeError`). Methods accept any iterable (`{1}.union([2], range(3))`) and can take
several arguments at once.

**Real-world patterns:**

```python
# What changed between two snapshots?
added   = new_ids - old_ids
removed = old_ids - new_ids

# Visited-tracking in graph search (BFS/DFS) - O(1) "seen it?" checks
seen = set()

# Are all items unique?
has_duplicates = len(items) != len(set(items))
```

**`frozenset` is hashed by content and cached.** Two frozensets with equal contents are
equal and hash the same, which makes them perfect keys for *unordered* pairs or groups,
such as edges in an undirected graph.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Unique visitors | 🟢 |
| 2 | Add and discard | 🟢 |
| 3 | Shared interests | 🟢 |
| 4 | Club membership | 🟢 |
| 5 | Unique words, sorted | 🟡 |
| 6 | Missing numbers | 🟡 |
| 7 | Subset checks | 🟡 |
| 8 | Unique friend pairs | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. When would you use a set instead of a list?</b></summary>

When you need **uniqueness** or **fast membership tests** and don't care about order or
duplicates. `x in set` is O(1) on average, while `x in list` is O(n). Sets also give
you mathematical operations (union, intersection, difference) for free.
</details>

<details>
<summary><b>Q2. How do you remove duplicates from a list while keeping the order?</b></summary>

`list(dict.fromkeys(items))`. Dicts preserve insertion order and ignore duplicate keys.
`list(set(items))` removes duplicates but loses the order.
</details>

<details>
<summary><b>Q3. What's the difference between <code>remove()</code> and <code>discard()</code>?</b></summary>

Both delete an item. `remove()` raises `KeyError` if the item is missing.
`discard()` silently does nothing.
</details>

<details>
<summary><b>Q4. What is a <code>frozenset</code> and why does it exist?</b></summary>

An immutable set. Because it can't change, it's hashable, so it can be a dictionary
key or an element of another set. A regular `set` can be neither.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can create a set (including an empty one) and remove duplicates
- [ ] I know the difference between `remove()` and `discard()`
- [ ] I can use `|`, `&`, `-` and `^`
- [ ] I can explain why `in` is faster on a set than on a list
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge using `frozenset`

---

## 📚 Further reading

- [Tutorial - Sets](https://docs.python.org/3/tutorial/datastructures.html#sets)
- [Set types - set, frozenset](https://docs.python.org/3/library/stdtypes.html#set-types-set-frozenset)
- [Python wiki - Time complexity](https://wiki.python.org/moin/TimeComplexity)
- [Glossary - hashable](https://docs.python.org/3/glossary.html#term-hashable)

---

[⬅️ Day 11](../Day-11-Dictionaries/README.md) · [🏠 Course Home](../README.md) · [Day 13 ➡️](../Day-13-Comprehensions/README.md)
