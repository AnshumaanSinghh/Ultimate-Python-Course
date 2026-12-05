# Day 11 - Dictionaries

> **Phase 2 - Data Structures & Functions** · ⏱️ ~60 min · Level: 🟢 Beginner

[⬅️ Day 10 - Tuples & Unpacking](../Day-10-Tuples-and-Unpacking/README.md) · [🏠 Course Home](../README.md) · [Day 12 - Sets ➡️](../Day-12-Sets/README.md)

---

## 🎯 What you'll learn today

- What a **dictionary** is: a collection of **key → value** pairs
- How to read values safely with `[]` and `.get()`
- How to add, change and remove entries
- How to loop over `keys()`, `values()` and `items()`
- Useful methods: `update()`, `pop()`, `setdefault()`, `|` merging
- **Counting** and **grouping** with dictionaries (two patterns you'll use forever)
- **Nested** dictionaries for structured data
- Why keys must be **hashable**

---

## 📖 Lesson

### 1. What is a dictionary?

A list finds things by **position** (`items[0]`). A dictionary finds things by
**key**, like looking up a word in a real dictionary to find its meaning.

```python
ages = {"Ana": 28, "Ben": 34, "Cara": 25}
#        key : value
print(ages["Ben"])        # 34
```

- Written with **curly braces** `{}`, with `key: value` pairs separated by commas
- **Keys are unique**. Assigning to an existing key replaces its value.
- Values can be **anything**. Keys must be **immutable/hashable** (str, int, tuple...).
- Since Python 3.7, dictionaries **remember insertion order**.

```python
empty = {}                                 # empty dict (NOT an empty set!)
person = dict(name="Ana", age=28)          # dict() with keyword arguments
pairs = dict([("x", 1), ("y", 2)])         # from a list of (key, value) tuples
```

### 2. Reading values: `[]` vs `.get()`

```python
ages = {"Ana": 28, "Ben": 34}
print(ages["Ana"])            # 28
# print(ages["Zoe"])          # KeyError: 'Zoe'

print(ages.get("Zoe"))        # None - no crash
print(ages.get("Zoe", 0))     # 0    - your own default
print("Ana" in ages)          # True - `in` checks KEYS, not values
```

Use `[]` when the key **must** exist (a missing key is a bug). Use `.get()` when a
missing key is normal.

### 3. Adding, changing and removing

```python
ages["Dev"] = 41              # add a new key
ages["Ana"] = 29              # change an existing key
removed = ages.pop("Ben")     # remove and return the value (34)
ages.pop("Zoe", None)         # no error if missing when you give a default
del ages["Dev"]               # delete (KeyError if missing)
ages.update({"Eve": 22, "Ana": 30})   # add/overwrite several at once
ages.clear()                  # empty it
```

### 4. Looping

```python
prices = {"apple": 0.5, "bread": 2.25, "milk": 1.1}

for item in prices:                  # looping a dict gives its KEYS
    print(item)

for price in prices.values():        # just the values
    print(price)

for item, price in prices.items():   # (key, value) tuples, unpacked
    print(f"{item}: {price:.2f}")
```

### 5. Counting and grouping patterns

**Counting** how often something appears:

```python
words = ["red", "blue", "red", "green", "red"]
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
print(counts)        # {'red': 3, 'blue': 1, 'green': 1}
```

**Grouping** items into lists:

```python
names = ["Ana", "Ben", "Alex", "Bea", "Cara"]
by_letter = {}
for name in names:
    first = name[0]
    if first not in by_letter:
        by_letter[first] = []
    by_letter[first].append(name)
print(by_letter)     # {'A': ['Ana', 'Alex'], 'B': ['Ben', 'Bea'], 'C': ['Cara']}
```

`by_letter.setdefault(first, []).append(name)` does the same thing in one line.

### 6. Nested dictionaries

Dictionaries can hold other dictionaries (and lists). That's how JSON data
from the web looks (Day 23).

```python
users = {
    "ana": {"age": 28, "langs": ["Python", "SQL"]},
    "ben": {"age": 34, "langs": ["Go"]},
}
print(users["ana"]["langs"][0])         # Python
users["ben"]["langs"].append("Rust")
```

### 7. Merging dictionaries

```python
defaults = {"theme": "light", "size": 12}
user = {"size": 16}
settings = defaults | user              # Python 3.9+: {'theme': 'light', 'size': 16}
settings = {**defaults, **user}         # works on older versions too
```

When keys clash, the **right-hand** dictionary wins.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `ages["Zoe"]` for a missing key | `KeyError: 'Zoe'` | `ages.get("Zoe")` or check `"Zoe" in ages` |
| `{}` to make an empty set | You get an empty **dict** | Use `set()` for an empty set |
| `if 28 in ages:` to search values | Always `False`, because `in` checks **keys** | `if 28 in ages.values():` |
| A list as a key: `{[1, 2]: "x"}` | `TypeError: unhashable type: 'list'` | Use a tuple: `{(1, 2): "x"}` |
| Changing a dict's size while looping over it | `RuntimeError: dictionary changed size during iteration` | Loop over `list(d)` or build a new dict |
| `dict.fromkeys(names, [])` | Every key shares the **same** list | Use a loop or comprehension (Day 13) |

---

## 🧠 Pro Corner

**How dicts are so fast.** A dict is a **hash table**. To store `d[key] = value`,
Python computes `hash(key)` (an integer) and uses it to choose a slot. Lookups,
insertions and deletions are **O(1) on average**, whether the dict has 10 keys or
10 million. Collisions are resolved by *open addressing*: probing other slots in a
pseudo-random sequence.

**Why keys must be hashable.** If a key could change after insertion, its hash would
change and the dict could never find it again. So keys must be immutable, or more
precisely implement `__hash__` and `__eq__` consistently: **objects that compare
equal must have equal hashes.** Fun consequence: `1`, `1.0` and `True` are equal and
hash the same, so they're the *same key*:

```python
d = {1: "int"}
d[1.0] = "float"
d[True] = "bool"
print(d)     # {1: 'bool'}
```

**Compact, ordered dicts (3.6+).** CPython stores entries in a dense array in insertion
order, plus a small sparse index table of slot → entry position. That saves 20-25% memory
compared with the old layout, makes iteration fast, and gives ordering "for free". Order
became a language guarantee in 3.7.

**Hash randomisation.** String hashes are salted per process (`PYTHONHASHSEED`), so
`hash("abc")` differs between runs. This defends against hash-flooding DoS attacks.
Never persist `hash()` values.

**Views are live.** `keys()`, `values()` and `items()` return *view objects* that reflect
later changes. `keys()` and `items()` even support set operations:

```python
a = {"x": 1, "y": 2}
b = {"y": 3, "z": 4}
print(a.keys() & b.keys())    # {'y'}
```

**Pick the right tool:** `collections.Counter` for counting, `defaultdict(list)` for
grouping and `ChainMap` for layered config (Day 26). Use `dict.get` for optional keys,
and `try/except KeyError` (EAFP, Day 22) when the key is *usually* present.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), write your code under each exercise, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Build a profile | 🟢 |
| 2 | Safe lookups | 🟢 |
| 3 | Update the menu | 🟢 |
| 4 | Loop over items | 🟢 |
| 5 | Count the letters | 🟡 |
| 6 | Group by length | 🟡 |
| 7 | Nested data | 🟡 |
| 8 | Invert a dictionary | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the time complexity of dictionary lookup, and why?</b></summary>

O(1) on average, because dicts are hash tables: the key's hash points directly to a
slot. The worst case is O(n) when many keys collide, which is rare with good hashes and
mitigated by hash randomisation.
</details>

<details>
<summary><b>Q2. Why can't a list be a dictionary key?</b></summary>

Lists are mutable, so they're unhashable: if a list changed after being used as a key,
its hash would change and the entry would be lost. Use a tuple (if all its items are
hashable) or a `frozenset` instead.
</details>

<details>
<summary><b>Q3. Are dictionaries ordered?</b></summary>

Yes. Since Python 3.7, dicts preserve insertion order as a language guarantee (it was a
CPython implementation detail in 3.6). Updating an existing key's value does not
move it. Deleting and re-inserting a key moves it to the end.
</details>

<details>
<summary><b>Q4. What's the difference between <code>d[key]</code>, <code>d.get(key)</code> and <code>d.setdefault(key, default)</code>?</b></summary>

`d[key]` raises `KeyError` if the key is missing. `d.get(key, default)` returns the
default (or `None`) without changing the dict. `d.setdefault(key, default)` returns the
existing value or **inserts** the default and returns it, which is handy for grouping.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can create a dict and read values with `[]` and `.get()`
- [ ] I can add, update and remove keys
- [ ] I can loop over `keys()`, `values()` and `items()`
- [ ] I can count items and group items with a dict
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I can explain why `{1: "a", True: "b"}` has only one key

---

## 📚 Further reading

- [Tutorial - Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
- [Mapping types - dict](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict)
- [Glossary - hashable](https://docs.python.org/3/glossary.html#term-hashable)
- [PEP 584 - Union operators for dict](https://peps.python.org/pep-0584/)
- [FAQ - How are dictionaries implemented?](https://docs.python.org/3/faq/design.html#how-are-dictionaries-implemented-in-cpython)

---

[⬅️ Day 10](../Day-10-Tuples-and-Unpacking/README.md) · [🏠 Course Home](../README.md) · [Day 12 ➡️](../Day-12-Sets/README.md)
