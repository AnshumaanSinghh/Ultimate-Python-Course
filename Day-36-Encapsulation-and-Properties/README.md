# Day 36 - Encapsulation & Properties

> **Phase 4 - Object-Oriented Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 35 - Magic Methods](../Day-35-Magic-Methods/README.md) · [🏠 Course Home](../README.md) · [Day 37 - Dataclasses & Enums ➡️](../Day-37-Dataclasses-and-Enums/README.md)

---

## 🎯 What you'll learn today

- What **encapsulation** means and Python's "we're all consenting adults" approach
- The `_protected` naming convention and `__private` **name mangling**
- `@property`: computed attributes, **read-only** attributes and **validation** with setters
- Why Python doesn't need Java-style `get_x()` / `set_x()` methods
- `functools.cached_property` for expensive values computed once
- `__slots__`: saving memory and preventing typos in attribute names

---

## 📖 Lesson

### 1. Encapsulation

**Encapsulation** means keeping an object's internal data behind a clear public
interface, so the object can **protect its own rules** (a balance never negative,
a temperature never below absolute zero).

Python has no `private` keyword. Instead it relies on **conventions** and a few
tools. The motto is *"we're all consenting adults here"*: you signal what's
internal, and other developers respect it.

### 2. `_single_underscore`: "internal, please don't touch"

```python
class Account:
    def __init__(self, owner, balance):
        self.owner = owner          # public
        self._balance = balance     # "protected": internal by convention
```

`acc._balance` still works, but the underscore tells everyone *"this is an
implementation detail, so it may change without warning."* Linters and IDEs warn
when you touch it from outside. `from module import *` skips `_names`.

### 3. `__double_underscore`: name mangling

```python
class Account:
    def __init__(self, balance):
        self.__balance = balance    # stored as _Account__balance

acc = Account(100)
acc.__balance           # AttributeError!
acc._Account__balance   # 100 - still reachable, just renamed
```

Python renames `__name` to `_ClassName__name` inside the class. It's **not
security**. Its real purpose is to avoid **accidental clashes** when a subclass
uses the same attribute name. Most code uses a single underscore.

### 4. `@property`: attributes with superpowers

A property looks like a plain attribute from the outside but runs a method:

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius        # goes through the setter below!

    @property
    def radius(self):               # getter: c.radius
        return self._radius

    @radius.setter
    def radius(self, value):        # setter: c.radius = 5
        if value <= 0:
            raise ValueError("radius must be positive")
        self._radius = value

    @property
    def area(self):                 # computed, read-only
        return 3.14159 * self._radius ** 2

c = Circle(2)
c.radius = 3        # validated
c.area              # 28.27...  (no parentheses!)
c.area = 10         # AttributeError: property has no setter
c.radius = -1       # ValueError: radius must be positive
```

Three kinds of property:

| Kind | How | Example |
|------|-----|---------|
| **Computed** | getter only, calculated from other data | `area`, `full_name` |
| **Read-only** | getter only, returns a `_private` value | `balance`, `id` |
| **Validated** | getter + setter that checks the value | `radius`, `age`, `email` |

There's also `@x.deleter`, which runs on `del obj.x`. It's rarely needed.

### 5. Why not `get_radius()` / `set_radius()`?

In Java you write getters and setters "just in case". In Python you **start
with a plain attribute**. If you later need validation, turn it into a property
and **no calling code changes**: `c.radius = 5` keeps working. Don't write
getters and setters that do nothing.

### 6. `cached_property`: compute once, reuse

```python
from functools import cached_property

class Report:
    def __init__(self, numbers):
        self.numbers = numbers

    @cached_property
    def stats(self):                 # runs once, then stored on the instance
        print("computing...")
        return {"mean": sum(self.numbers) / len(self.numbers)}
```

The first `report.stats` computes and caches the value. Later accesses are
instant. To invalidate it: `del report.stats`.

### 7. `__slots__`: fixed attributes, less memory

```python
class Point:
    __slots__ = ("x", "y")          # ONLY these attributes are allowed

    def __init__(self, x, y):
        self.x, self.y = x, y

p = Point(1, 2)
p.z = 3        # AttributeError: 'Point' object has no attribute 'z'
```

Normal objects store attributes in a per-instance `__dict__`. With `__slots__`
there's no `__dict__`. Attributes live in fixed slots. That means **less memory**
(useful with millions of objects), slightly **faster** access, and typos like
`p.xx = 5` raise an error instead of silently creating a new attribute.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `self.radius = value` *inside* the `radius` setter | `RecursionError`: the setter calls itself forever | Store in `self._radius` |
| Validating only in `__init__` | `obj.age = -5` later bypasses the check | Put validation in a property setter and have `__init__` assign through it |
| Writing `get_x()` / `set_x()` for every attribute | Verbose, un-Pythonic | Plain attributes first; properties when needed |
| Expecting `__private` to be secure | It's only renamed (`_Class__private`) | Treat it as a clash-avoidance tool, not security |
| Calling a property like a method: `c.area()` | `TypeError: 'float' object is not callable` | Access it without parentheses |
| Expensive work in a property | `obj.total` *looks* cheap but takes seconds | Use `cached_property` or a clearly named method |
| Using `cached_property` with `__slots__` | `TypeError`: no `__dict__` to cache into | Add `"__dict__"` to the slots or drop the cache |

---

## 🧠 Pro Corner

**Properties are descriptors.** A *descriptor* is any object with `__get__`
(and optionally `__set__` / `__delete__`) that lives on a class. `property` is a
**data descriptor** because it defines `__set__` (even a read-only property raises
from it). Data descriptors take priority over the instance `__dict__`. That's why
`c.radius = 5` always goes through the setter, even if `c.__dict__["radius"]`
exists. Functions are *non-data* descriptors, so instance attributes can shadow
methods.

**Write your own reusable validator** instead of copy-pasting property setters:

```python
class Positive:
    def __set_name__(self, owner, name):     # called when the class is created
        self.private_name = "_" + name
    def __get__(self, obj, objtype=None):
        if obj is None:
            return self                      # accessed on the class itself
        return getattr(obj, self.private_name)
    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.private_name[1:]} must be positive")
        setattr(obj, self.private_name, value)

class Order:
    quantity = Positive()
    price = Positive()
```

Django model fields, SQLAlchemy columns and `dataclasses.field` are built on
this protocol.

**`cached_property` is a non-data descriptor.** On first access it computes the
value and writes it into `instance.__dict__` under the same name. From then on,
the instance dict wins and the descriptor isn't even called. That's why
`del obj.stats` resets it, and why it needs a `__dict__`. Since 3.12 it no
longer holds a lock, so concurrent first accesses may compute twice.

**`__slots__` details:**

- Each slot is itself a descriptor on the class (`Point.x` is a `member_descriptor`).
- Subclasses without their own `__slots__` get a `__dict__` again, so declare
  `__slots__ = ()` in subclasses to keep the savings.
- Slotted objects need `"__weakref__"` in the slots to support weak references.
- `@dataclass(slots=True)` (3.10+) generates slots for you.
- Typical saving: from ~150+ bytes per instance down to ~50, plus faster attribute access.

**`__getattr__` vs `__getattribute__`.** `__getattribute__` runs on *every*
attribute access (dangerous to override, and easy to cause infinite recursion).
`__getattr__` runs only when normal lookup fails, which is the safe hook for
lazy attributes and delegation.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py) and run `python exercises.py` to check yourself.

| # | Exercise | Level |
|---|----------|-------|
| 1 | `Thermometer` with a validated `celsius` and computed `fahrenheit` | 🟢 |
| 2 | `Person` with a cleaned-up `name` property | 🟢 |
| 3 | `Circle` with read/write `diameter` | 🟢 |
| 4 | `BankAccount` with a name-mangled balance | 🟡 |
| 5 | `Point` with `__slots__` | 🟡 |
| 6 | `User` with a write-only password | 🟡 |
| 7 | A reusable `Positive` descriptor | 🔴 |
| 8 | `Dataset` with a cached, invalidated property | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. Does Python have private attributes?</b></summary>

Not enforced ones. A single underscore (`_x`) is a convention meaning "internal".
A double underscore (`__x`) triggers name mangling to `_ClassName__x`, which
prevents accidental clashes in subclasses but can still be accessed deliberately.
</details>

<details>
<summary><b>Q2. Why use <code>@property</code> instead of getter and setter methods?</b></summary>

Properties keep the simple `obj.x` syntax while letting you add validation or
computation later **without changing any calling code**. So you can start with
plain public attributes and upgrade only when needed.
</details>

<details>
<summary><b>Q3. What is a descriptor?</b></summary>

An object defining `__get__`, `__set__` and/or `__delete__`, stored as a class
attribute, that customises attribute access on instances. Properties, methods,
`classmethod`, `staticmethod`, `__slots__` members and `cached_property` are all
descriptors.
</details>

<details>
<summary><b>Q4. What are <code>__slots__</code> and when would you use them?</b></summary>

A class-level declaration of the allowed attribute names. Instances then have no
`__dict__`, which saves memory, speeds up access and blocks typo attributes.
Use it for classes with many instances and a fixed set of fields.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I know what `_name` and `__name` signal, and what name mangling really does
- [ ] I can write computed, read-only and validated properties
- [ ] My setters store data in `self._name` (no infinite recursion!)
- [ ] I can explain when `__slots__` and `cached_property` help
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I wrote a descriptor with `__set_name__`

---

## 📚 Further reading

- [`property`](https://docs.python.org/3/library/functions.html#property)
- [Descriptor HowTo Guide](https://docs.python.org/3/howto/descriptor.html)
- [`functools.cached_property`](https://docs.python.org/3/library/functools.html#functools.cached_property)
- [Data model - `__slots__`](https://docs.python.org/3/reference/datamodel.html#slots)
- [Tutorial - private variables and name mangling](https://docs.python.org/3/tutorial/classes.html#private-variables)

---

[⬅️ Day 35](../Day-35-Magic-Methods/README.md) · [🏠 Course Home](../README.md) · [Day 37 ➡️](../Day-37-Dataclasses-and-Enums/README.md)
