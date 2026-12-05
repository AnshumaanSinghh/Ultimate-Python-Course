# Day 35 - Magic Methods

> **Phase 4 - Object-Oriented Python** · ⏱️ ~70 min · Level: 🟡 Intermediate

[⬅️ Day 34 - Polymorphism & ABCs](../Day-34-Polymorphism-and-ABCs/README.md) · [🏠 Course Home](../README.md) · [Day 36 - Encapsulation & Properties ➡️](../Day-36-Encapsulation-and-Properties/README.md)

---

## 🎯 What you'll learn today

- What **magic (dunder) methods** are and how Python calls them for you
- `__repr__` vs `__str__`: one for developers, one for users
- Comparisons with `__eq__`, `__lt__`... and `functools.total_ordering`
- Why `__eq__` and `__hash__` must agree, and what returning `NotImplemented` means
- Operator overloading: `__add__`, `__mul__`, and the **reflected** `__radd__` / `__rmul__`
- Making containers: `__len__`, `__getitem__`, `__contains__`, `__iter__`
- `__bool__` (truthiness) and `__call__` (objects you can call like functions)

---

## 📖 Lesson

### 1. What are magic methods?

Methods named `__like_this__` ("dunder" = **d**ouble **under**score) are hooks that
Python calls **automatically** when you use built-in syntax:

| You write | Python calls |
|-----------|--------------|
| `len(x)` | `x.__len__()` |
| `str(x)`, `print(x)` | `x.__str__()` |
| `a + b` | `a.__add__(b)` |
| `a == b` | `a.__eq__(b)` |
| `x[0]` | `x.__getitem__(0)` |
| `for item in x` | `x.__iter__()` |
| `x()` | `x.__call__()` |

You've already met one: `__init__`. By implementing these, **your** classes behave
like built-in types. This set of hooks is called the **Python data model**.

### 2. `__repr__` vs `__str__`

```python
class Book:
    def __init__(self, title, author):
        self.title, self.author = title, author

    def __repr__(self):                 # for developers: unambiguous
        return f"Book({self.title!r}, {self.author!r})"

    def __str__(self):                  # for end users: readable
        return f"{self.title} by {self.author}"

b = Book("Dune", "Frank Herbert")
print(b)          # Dune by Frank Herbert          (__str__)
b                 # Book('Dune', 'Frank Herbert')  (__repr__ in the REPL)
print([b])        # [Book('Dune', 'Frank Herbert')] - containers use __repr__!
f"{b!r}"          # forces __repr__ inside an f-string
```

- **Always write `__repr__`.** If there's no `__str__`, Python falls back to `__repr__`.
- A good `__repr__` looks like the code that would recreate the object.

### 3. Comparisons

```python
from functools import total_ordering

@total_ordering                      # fills in <=, >, >= from __eq__ and __lt__
class Version:
    def __init__(self, text):
        self.parts = tuple(int(p) for p in text.split("."))

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented    # "I don't know how" - NOT False
        return self.parts == other.parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts < other.parts

sorted([Version("1.10"), Version("1.2")])   # 1.2 comes first - correct!
```

**`NotImplemented`** is a special value that tells Python "try the other
object's method". If both sides return it, `==` falls back to identity and
`<` raises `TypeError`. Don't confuse it with the `NotImplementedError` exception.

### 4. `__eq__` and `__hash__` go together

Dict keys and set members need a **hash**. The rule: **objects that are equal must
have equal hashes.** If you define `__eq__`, Python sets `__hash__ = None`, so your
objects become unhashable until you also define `__hash__`:

```python
def __hash__(self):
    return hash(self.parts)     # hash the same fields that __eq__ compares
```

Only make objects hashable if the compared fields **never change** after creation.

### 5. Arithmetic operators

```python
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):            # v1 + v2
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):           # v * 3
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__                   # 3 * v  (the REFLECTED version)
```

For `3 * v`, Python first tries `int.__mul__(3, v)`, which returns `NotImplemented`.
It then tries the reflected `v.__rmul__(3)`. The same idea makes `sum(vectors)` work:
`sum` starts with `0`, so `0 + v` needs `__radd__`.

Operators should **return a new object** and leave the operands unchanged.
In-place versions (`__iadd__` for `+=`) may modify `self` and return it.

### 6. Containers and iteration

```python
class Playlist:
    def __init__(self, songs):
        self._songs = list(songs)
    def __len__(self):            return len(self._songs)      # len(p)
    def __getitem__(self, i):     return self._songs[i]        # p[0], p[1:3]
    def __contains__(self, song): return song in self._songs   # "x" in p
    def __iter__(self):           return iter(self._songs)     # for s in p
```

Writing `__iter__` as a **generator** (with `yield`, Day 27) is the easiest way to
make an object iterable.

### 7. Truthiness and callables

```python
class Cart:
    def __init__(self): self.items = []
    def __bool__(self): return bool(self.items)   # `if cart:` -> False when empty

class Multiplier:
    def __init__(self, factor): self.factor = factor
    def __call__(self, x):      return x * self.factor

double = Multiplier(2)
double(21)     # 42 - an object that acts like a function but remembers state
```

Without `__bool__`, Python uses `__len__` (0 means falsy). With neither, every
object is truthy.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `__str__` returns a non-string (e.g. a number) | `TypeError: __str__ returned non-string` | Always return `str` |
| Returning `False` from `__eq__` for unknown types | Breaks comparisons with types that *do* know how to compare | `return NotImplemented` |
| Defining `__eq__` but not `__hash__` | `TypeError: unhashable type` in sets/dicts | Add `__hash__` over the same (immutable) fields |
| Hashing mutable fields | Objects get "lost" in a set after you change them | Only hash fields that never change |
| `raise NotImplementedError` in `__add__` | `3 + obj` crashes instead of trying `__radd__` | `return NotImplemented` |
| `sum(vectors)` fails with `TypeError: unsupported operand ... int and Vector` | `sum` starts at `0` | Implement `__radd__` that handles `0`, or `sum(vs, Vector(0, 0))` |
| `__add__` modifies `self` | `a + b` silently changes `a` | Return a **new** object |

---

## 🧠 Pro Corner

**Special methods are looked up on the type, not the instance.** `len(x)` calls
`type(x).__len__(x)` directly, skipping the instance `__dict__` and even
`__getattribute__`. Assigning `obj.__len__ = lambda: 5` does nothing for
`len(obj)`. This is both a speed optimisation (C slots like `tp_as_sequence`)
and a correctness guarantee.

**The full binary operator algorithm** for `a + b`:

1. If `type(b)` is a **subclass** of `type(a)` and overrides `__radd__`, try `b.__radd__(a)` **first**.
2. Otherwise try `a.__add__(b)`. If it returns `NotImplemented`...
3. ...try `b.__radd__(a)` (only if the types differ).
4. If everything returns `NotImplemented`, raise `TypeError`.

Rule 1 lets subclasses take control of mixed operations.

**`==` fallback.** If both `__eq__` calls return `NotImplemented`, `==` falls
back to **identity** (`a is b`), and `!=` to its negation. `__ne__` is derived
from `__eq__` automatically (3.0+), so you rarely write it.

**`total_ordering` trade-offs.** The generated methods are slower than
hand-written ones and can produce confusing tracebacks. For hot paths, or when
comparing on a key, `@dataclass(order=True)` (Day 37) is usually better.

**More hooks worth knowing:**

| Method | Used by |
|--------|---------|
| `__format__(spec)` | `f"{money:.2f}"`, `format()` |
| `__index__` | Using your object as a list index, `bin()`, slicing |
| `__enter__` / `__exit__` | `with` statements (Day 29) |
| `__getattr__` | Called only when normal lookup fails, which makes delegation and proxies easy |
| `__class_getitem__` | `MyClass[int]` generics syntax |
| `__missing__` | `dict` subclasses: called on a missing key (how `defaultdict` works) |
| `__slots__` | Not a method, but part of the data model (Day 36) |

**Iterator vs iterable.** An *iterable* has `__iter__` returning a new
iterator each time. An *iterator* has `__next__` **and** an `__iter__` that
returns `self`. Make containers iterables (generator `__iter__`) so they can be
looped over many times. Returning `self` from a container's `__iter__` makes it
single-use.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py) and run `python exercises.py` to check yourself.

| # | Exercise | Level |
|---|----------|-------|
| 1 | `Book` with `__str__` and `__repr__` | 🟢 |
| 2 | `Money` equality and hashing | 🟢 |
| 3 | `Playlist` container protocol | 🟢 |
| 4 | `Vector2D` operator overloading | 🟡 |
| 5 | Sortable `Version` with `total_ordering` | 🟡 |
| 6 | Re-iterable `Countdown` | 🟡 |
| 7 | `Money` that works with `sum()` and `bool()` | 🔴 |
| 8 | Callable `Polynomial` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the difference between <code>__str__</code> and <code>__repr__</code>?</b></summary>

`__repr__` is the unambiguous, developer-facing representation (ideally valid code
to recreate the object), used by the REPL, debuggers and containers. `__str__` is
the readable, user-facing text used by `print()` and `str()`. If `__str__` is
missing, `__repr__` is used.
</details>

<details>
<summary><b>Q2. Why does defining <code>__eq__</code> make objects unhashable?</b></summary>

Equal objects must have equal hashes. The default hash is based on identity,
which would break that rule once `__eq__` compares by value. So Python sets
`__hash__ = None` and you must define a hash consistent with `__eq__`.
</details>

<details>
<summary><b>Q3. What is the difference between <code>NotImplemented</code> and <code>NotImplementedError</code>?</b></summary>

`NotImplemented` is a singleton **value** returned by binary dunder methods to
say "I can't handle this type; try the reflected method on the other operand".
`NotImplementedError` is an **exception** raised to signal an abstract or unfinished
method.
</details>

<details>
<summary><b>Q4. How does <code>3 * vector</code> work if <code>int</code> knows nothing about vectors?</b></summary>

`int.__mul__(3, vector)` returns `NotImplemented`, so Python calls the reflected
`vector.__rmul__(3)`. Defining `__rmul__` on the vector class makes it work.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] Every class I write has a useful `__repr__`
- [ ] I return `NotImplemented` (not `False` or an exception) for unsupported types
- [ ] I keep `__eq__` and `__hash__` consistent
- [ ] I can make a class work with `len`, `in`, indexing and `for`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) My `Money` works with `sum()` and my `Polynomial` is callable

---

## 📚 Further reading

- [Data model - special method names](https://docs.python.org/3/reference/datamodel.html#special-method-names)
- [Emulating numeric types (incl. reflected operands)](https://docs.python.org/3/reference/datamodel.html#emulating-numeric-types)
- [`functools.total_ordering`](https://docs.python.org/3/library/functools.html#functools.total_ordering)
- [`object.__hash__`](https://docs.python.org/3/reference/datamodel.html#object.__hash__)

---

[⬅️ Day 34](../Day-34-Polymorphism-and-ABCs/README.md) · [🏠 Course Home](../README.md) · [Day 36 ➡️](../Day-36-Encapsulation-and-Properties/README.md)
