# Day 37 - Dataclasses & Enums

> **Phase 4 - Object-Oriented Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 36 - Encapsulation & Properties](../Day-36-Encapsulation-and-Properties/README.md) · [🏠 Course Home](../README.md) · [Day 38 - Project: Library Management ➡️](../Day-38-Project-Library-Management/README.md)

---

## 🎯 What you'll learn today

- Why "data-holding" classes are full of boilerplate, and how `@dataclass` removes it
- Default values, and why mutable defaults need `field(default_factory=...)`
- Immutable, hashable **frozen** dataclasses and `dataclasses.replace()`
- Sorting with `order=True`, and validation with `__post_init__`
- **Enums**: a fixed set of named constants, with `auto()`, methods, `IntEnum` and `Flag`
- How dataclasses and enums work together to model real data

---

## 📖 Lesson

### 1. The problem: boilerplate

A class that mostly *holds data* needs `__init__`, `__repr__` and `__eq__`, and
each one repeats every field name:

```python
class PlainBook:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __repr__(self):
        return f"PlainBook(title={self.title!r}, author={self.author!r}, pages={self.pages!r})"

    def __eq__(self, other):
        if not isinstance(other, PlainBook):
            return NotImplemented
        return (self.title, self.author, self.pages) == (other.title, other.author, other.pages)
```

Add a field and you must remember to update three methods.

### 2. Your first dataclass

The `@dataclass` decorator reads the **annotated** class variables and writes
those methods for you:

```python
from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    pages: int

dune = Book("Dune", "Frank Herbert", 412)
print(dune)                                        # Book(title='Dune', author='Frank Herbert', pages=412)
print(dune == Book("Dune", "Frank Herbert", 412))  # True
```

> ⚠️ The annotations are **not enforced** at runtime. `Book("Odd", "Nobody", "lots")`
> works. Type checkers like mypy (Day 39) catch that kind of mistake.

### 3. Defaults and `default_factory`

```python
from dataclasses import dataclass, field

@dataclass
class Student:
    name: str                                          # required
    year: int = 1                                      # optional
    courses: list[str] = field(default_factory=list)   # new list per student
```

Writing `courses: list = []` raises `ValueError: mutable default ... is not allowed`.
Every student would share **one** list. `default_factory=list` calls `list()`
each time a student is created.

Just like function parameters, fields **without** defaults must come first.

### 4. Frozen dataclasses

```python
@dataclass(frozen=True)
class Coordinate:
    lat: float
    lon: float

london = Coordinate(51.51, -0.13)
london.lat = 0            # FrozenInstanceError: cannot assign to field 'lat'
places = {london}         # frozen + eq -> hashable, so it works in sets/dict keys
moved = replace(london, lat=52.0)   # "change" it by making a modified copy
```

Use frozen dataclasses for **value objects**: money amounts, coordinates, dates
and configuration. They're safe to share because nobody can change them.

### 5. Ordering

`order=True` adds `<`, `<=`, `>`, `>=`. Instances compare like **tuples of
their fields**, in declaration order:

```python
@dataclass(order=True)
class Version:
    major: int
    minor: int
    patch: int = 0

sorted([Version(1, 10), Version(1, 2, 5), Version(0, 9, 9)])
# [Version(major=0, minor=9, patch=9), Version(major=1, minor=2, patch=5), Version(major=1, minor=10, patch=0)]
```

`field(compare=False)` leaves a field out of comparisons.

### 6. `__post_init__`

The generated `__init__` calls `__post_init__` after setting the fields. Use it to
**validate** input and **compute** derived fields:

```python
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)     # not an __init__ parameter

    def __post_init__(self):
        if self.width <= 0 or self.height <= 0:
            raise ValueError("width and height must be positive")
        self.area = self.width * self.height
```

### 7. Enums

An `Enum` is a set of named choices. A value must be **one of** them:

```python
from enum import Enum

class Weekday(Enum):
    MONDAY = 1
    TUESDAY = 2
    # ...

Weekday.MONDAY.name     # 'MONDAY'
Weekday.MONDAY.value    # 1
Weekday(1)              # Weekday.MONDAY   (lookup by value)
Weekday["MONDAY"]       # Weekday.MONDAY   (lookup by name)
list(Weekday)           # every member, in order
```

Why not just use strings like `"monday"`? A typo in a string (`"mondya"`) is a silent
bug. A typo in an enum (`Weekday.MONDYA`) is an immediate `AttributeError`.

### 8. `auto()` and methods

```python
from enum import Enum, auto

class Status(Enum):
    TODO = auto()          # 1
    IN_PROGRESS = auto()   # 2
    DONE = auto()          # 3

    def is_finished(self):
        return self is Status.DONE
```

### 9. `IntEnum` and `Flag`

```python
class Priority(IntEnum):        # members ARE ints
    LOW = 1
    HIGH = 3

Priority.HIGH > Priority.LOW    # True
Priority.HIGH == 3              # True  (a plain Enum would say False)

class Permission(Flag):         # members combine with |
    READ = auto()
    WRITE = auto()

rw = Permission.READ | Permission.WRITE
Permission.WRITE in rw          # True
```

Python 3.11 added `StrEnum`. On 3.10, write `class Color(str, Enum): ...` instead.

### 10. Together

```python
@dataclass
class Task:
    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO
```

Dataclasses describe **what a thing has**. Enums describe **which choice it is**.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `tags: list = []` in a dataclass | `ValueError: mutable default` | `tags: list = field(default_factory=list)` |
| Forgetting the annotation: `name = "x"` | It's a class attribute, **not** a field (missing from `__init__`) | Write `name: str = "x"` |
| A required field after a default one | `TypeError: non-default argument follows default argument` | Put required fields first, or use `kw_only=True` |
| `Weekday.MONDAY == 1` | `False` | Compare members (`is Weekday.MONDAY`) or use `IntEnum` |
| Computing a field once in `__post_init__`, then mutating the inputs | The computed field goes stale | Use a `@property` for derived values |
| Putting a non-frozen dataclass in a set | `TypeError: unhashable type` | Use `frozen=True` (or `unsafe_hash=True` if you really know why) |

---

## 🧠 Pro Corner

**How `@dataclass` works.** At class-creation time it walks `__annotations__`,
builds Python *source code* for `__init__`, `__repr__`, `__eq__` (and more,
depending on the options) and `exec`s it. The result is as fast as hand-written
code. There is no per-call magic. `inspect.signature(Rectangle.__init__)` shows
the signature it generated.

**Useful options:**

| Option | Effect |
|--------|--------|
| `frozen=True` | Immutable; assignment raises `FrozenInstanceError` |
| `order=True` | Generates `<` `<=` `>` `>=` (tuple comparison of fields) |
| `slots=True` (3.10+) | Uses `__slots__`: less memory, faster attribute access, no accidental new attributes |
| `kw_only=True` (3.10+) | All fields keyword-only; also `field(kw_only=True)` or a `_: KW_ONLY` sentinel |
| `eq=False` | Keep identity-based equality (useful for entities with an ID) |
| `unsafe_hash=True` | Force a `__hash__` on a mutable class (dangerous if fields change) |
| `match_args=True` (default) | Sets `__match_args__` for positional `match` patterns |

**Hashing rules:** `eq=True` with `frozen=False` sets `__hash__ = None`. A mutable
object whose hash depends on its fields could change while sitting inside a set or
dict and get "lost". Frozen dataclasses hash their fields.

**`field()` parameters:** `default`, `default_factory`, `init`, `repr`, `compare`,
`hash`, `kw_only`, `metadata` (free-form info for libraries). Use `InitVar[T]` for
`__init__` arguments that are passed to `__post_init__` but not stored.

**Helpers:** `asdict()` and `astuple()` deep-copy recursively, including nested
dataclasses, lists and dicts (handy before `json.dumps`). For big objects, a manual
dict is faster. `fields()` introspects, and `replace()` makes modified copies.

**Dataclass vs alternatives:**

| Tool | Use when |
|------|----------|
| `@dataclass` | General-purpose records with behaviour |
| `typing.NamedTuple` | Immutable, tuple-compatible, unpackable records |
| `TypedDict` | You must keep plain dicts (e.g. JSON) but want type checking |
| attrs (3rd party) | More validators/converters; dataclasses' ancestor |
| pydantic (3rd party) | Runtime **validation and parsing** of untrusted input (APIs) |

**Enum internals.** Members are created once, when the class is defined, and are
**singletons**, so `is` comparison is safe and fast. A duplicate value creates
an *alias*. Add `@unique` to make duplicates an error. Override `_missing_` to
customise failed lookups (for example, case-insensitive parsing). Override
`_generate_next_value_` to change what `auto()` produces. `Flag` members are
bit masks: `auto()` yields 1, 2, 4, 8, and since 3.11 iterating a combined flag
yields its parts.

**Serialisation tip:** store `member.value` (or `.name`) in JSON or a database,
and rebuild with `MyEnum(value)` or `MyEnum[name]`. Never pickle enums into long-term storage.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each stub, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Point (defaults) | 🟢 |
| 2 | Color enum | 🟢 |
| 3 | Shopping cart (`default_factory`) | 🟢 |
| 4 | Frozen temperature with a property | 🟡 |
| 5 | Products sorted by price (`order=True` + hidden sort key) | 🟡 |
| 6 | Traffic light enum with a `next()` method | 🟡 |
| 7 | Permissions with `Flag` + a parser | 🔴 |
| 8 | Invoice with validation and computed totals | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What does <code>@dataclass</code> generate, and when would you NOT use it?</b></summary>

By default: `__init__`, `__repr__` and `__eq__` (plus `__match_args__`). With
options it can add ordering methods, `__hash__`, `__slots__`, and immutability. Skip it
when a class is mostly *behaviour* with little state, when you need heavy
runtime validation of untrusted input (use pydantic), or when equality should
be identity-based (entities). You can keep a dataclass and pass `eq=False` for that last case.
</details>

<details>
<summary><b>Q2. Why can't a dataclass field default to <code>[]</code>?</b></summary>

Defaults are evaluated once, when the class is defined, so every instance would share the
same list object. Mutating one instance's list would change all of them.
`field(default_factory=list)` calls `list()` per instance.
</details>

<details>
<summary><b>Q3. Why is a regular (non-frozen) dataclass unhashable?</b></summary>

With `eq=True`, equality depends on field values. If the hash also depended on
those values, mutating an object inside a set or dict would change its hash and
the container could no longer find it. So Python sets `__hash__ = None` unless the
class is frozen (or you explicitly opt in with `unsafe_hash=True`).
</details>

<details>
<summary><b>Q4. Enum vs constants like <code>RED = 1</code> at module level?</b></summary>

Enums group related constants in a namespace, are iterable, give readable reprs
(`Color.RED` instead of `1`), prevent invalid values (`Color(99)` raises), are
singletons (safe `is` checks), and type checkers can verify exhaustive `match`
statements over them.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can write a dataclass with required and default fields
- [ ] I know why `default_factory` exists
- [ ] I can make a frozen dataclass and copy it with `replace()`
- [ ] I can validate input in `__post_init__`
- [ ] I can create an `Enum`, look members up by name and value, and add methods
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and tried `slots=True` / `kw_only=True`

---

## 📚 Further reading

- [`dataclasses`: Data Classes](https://docs.python.org/3/library/dataclasses.html)
- [`enum`: Support for enumerations](https://docs.python.org/3/library/enum.html)
- [Enum HOWTO](https://docs.python.org/3/howto/enum.html)
- [PEP 557 - Data Classes](https://peps.python.org/pep-0557/)
- [PEP 435 - Adding an Enum type](https://peps.python.org/pep-0435/)

---

[⬅️ Day 36](../Day-36-Encapsulation-and-Properties/README.md) · [🏠 Course Home](../README.md) · [Day 38 ➡️](../Day-38-Project-Library-Management/README.md)
