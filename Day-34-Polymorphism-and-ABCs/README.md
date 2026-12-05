# Day 34 - Polymorphism & ABCs

> **Phase 4 - Object-Oriented Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 33 - Inheritance](../Day-33-Inheritance/README.md) · [🏠 Course Home](../README.md) · [Day 35 - Magic Methods ➡️](../Day-35-Magic-Methods/README.md)

---

## 🎯 What you'll learn today

- What **polymorphism** means: one interface, many implementations
- **Duck typing**: "if it walks like a duck and quacks like a duck..."
- Why Python prefers **EAFP** (try it) over type checks
- **Abstract base classes** (`abc.ABC`, `@abstractmethod`) to define interfaces
- The ready-made ABCs in `collections.abc` and the methods they give you for free
- A preview of **`typing.Protocol`**: duck typing that type checkers understand

---

## 📖 Lesson

### 1. Polymorphism: same call, different behaviour

*Poly* = many, *morph* = form. Different objects respond to the **same method
call** in their own way, so the calling code doesn't need to know which one it has:

```python
class Dog:
    def speak(self): return "Woof"

class Cat:
    def speak(self): return "Meow"

for animal in [Dog(), Cat()]:
    print(animal.speak())      # Woof, then Meow - same line of code
```

Without polymorphism you'd write `if type(animal) == Dog: ... elif ...` everywhere,
and every new animal would force you to edit all those `if`s.

Python's built-ins are polymorphic too: `len()` works on strings, lists and
dicts, and `+` adds numbers but joins strings.

### 2. Duck typing

> "If it walks like a duck and quacks like a duck, it's a duck."

Python doesn't care **what class** an object is, only whether it has the
**methods you call**. `Dog` and `Cat` above don't share a parent class at all.
Any object with a `.speak()` method works.

```python
class Robot:
    def speak(self): return "Beep"

def chorus(things):
    return [thing.speak() for thing in things]

chorus([Dog(), Cat(), Robot()])   # ['Woof', 'Meow', 'Beep']
```

A real example: functions that "accept a file" usually work with anything that has
`.read()` or `.write()`, such as real files, `io.StringIO` or network sockets.

### 3. EAFP: easier to ask forgiveness than permission

Instead of checking types first (**LBYL**, Look Before You Leap), Pythonic code
just tries and handles the failure:

```python
# LBYL - rigid: rejects perfectly good duck-typed objects
if isinstance(thing, Dog):
    thing.speak()

# EAFP - flexible: works with anything that can speak
try:
    sound = thing.speak()
except AttributeError:
    sound = "(silent)"
```

### 4. Abstract base classes: enforcing an interface

Duck typing is flexible, but sometimes you want to **guarantee** every subclass
implements certain methods. An **abstract base class (ABC)** does that:

```python
from abc import ABC, abstractmethod

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Charge `amount` and return a receipt string."""

    def receipt(self, amount):           # concrete method, shared by all
        return f"Receipt: {self.pay(amount)}"

class CreditCard(PaymentMethod):
    def pay(self, amount):
        return f"Charged {amount} to card"

PaymentMethod()       # TypeError: Can't instantiate abstract class PaymentMethod...
CreditCard().receipt(20)   # 'Receipt: Charged 20 to card'
```

- You **can't create** an instance of a class that still has abstract methods.
- A subclass that forgets to implement `pay` **fails when you create it**, not
  later in production when `pay()` is finally called.
- ABCs can also hold **concrete** shared methods (`receipt` above).

### 5. Ready-made ABCs: `collections.abc`

The standard library defines ABCs for container behaviour. Inherit from one,
implement a couple of required methods, and get the rest **for free**:

```python
from collections.abc import Sequence

class Playlist(Sequence):
    def __init__(self, songs):
        self._songs = list(songs)
    def __getitem__(self, index):      # required
        return self._songs[index]
    def __len__(self):                 # required
        return len(self._songs)

p = Playlist(["a", "b", "a"])
"b" in p, p.count("a"), p.index("b"), list(reversed(p))   # all free!
```

They're also great for checks: `isinstance(x, Iterable)`, `isinstance(x, Mapping)`.

### 6. Duck typing + type hints: `typing.Protocol` (preview)

A `Protocol` describes "anything with these methods" **without inheritance**.
That's duck typing that tools like mypy can check (more on Day 39):

```python
from typing import Protocol

class Speaker(Protocol):
    def speak(self) -> str: ...

def announce(thing: Speaker) -> str:   # Dog, Cat and Robot all qualify
    return thing.speak().upper()
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `if type(x) == Dog: ... elif type(x) == Cat: ...` | Every new type means editing this chain | Give each class the same method and just call it |
| Forgetting to inherit from `ABC` | `@abstractmethod` is silently ignored | `class Base(ABC):` (or `metaclass=ABCMeta`) |
| A subclass misses one abstract method | `TypeError: Can't instantiate abstract class ...` | Implement every `@abstractmethod` |
| `except Exception:` around a duck-typed call | Hides real bugs inside the method | Catch only `AttributeError` / `TypeError`, and keep the `try` small |
| `isinstance(x, list)` to accept "any sequence" | Tuples, ranges and custom sequences are rejected | `isinstance(x, collections.abc.Sequence)`, or just iterate |
| Raising `NotImplementedError` and calling it an "interface" | Errors only appear when the method is called | Use `@abstractmethod` for compile-time-ish safety |

---

## 🧠 Pro Corner

**How ABCs work.** `ABC` is just a class whose metaclass is `ABCMeta`. When the
class is created, `ABCMeta` collects every attribute with
`__isabstractmethod__ = True` into `cls.__abstractmethods__` (a frozenset).
`object.__new__` refuses to instantiate any class whose set is non-empty.
Abstract methods can have a body, and subclasses may call it via `super()`.

**Virtual subclasses.** `MyABC.register(SomeClass)` makes
`isinstance(SomeClass(), MyABC)` true **without inheritance** and without
checking any methods. That's how `tuple` counts as a `Sequence` and `dict` as a
`MutableMapping`.

**`__subclasshook__`: structural checks.** An ABC can decide membership by
looking at methods. `collections.abc.Iterable` does exactly this:

```python
class Closeable(ABC):
    @classmethod
    def __subclasshook__(cls, C):
        if cls is Closeable:
            if any("close" in B.__dict__ for B in C.__mro__):
                return True
        return NotImplemented

isinstance(open(__file__, encoding="utf-8"), Closeable)   # True - no inheritance!
```

Return `True`, `False` or `NotImplemented` (meaning "fall back to the normal rules").

**Nominal vs structural typing.** ABC inheritance is *nominal* ("I declared
that I'm a `PaymentMethod`"). Protocols are *structural* ("I have the right
methods, so I qualify"). Use ABCs when you want shared implementation and
explicit opt-in, and Protocols for loose coupling across libraries.
`@runtime_checkable` enables `isinstance()` with a Protocol, but it only checks
that the method names *exist*, not their signatures.

**Another kind of polymorphism: `functools.singledispatch`.** It chooses an
implementation based on the **type of the first argument**. It's ideal for adding
behaviour to types you don't own (like `int` or `list`) without `if isinstance`
chains:

```python
from functools import singledispatch

@singledispatch
def describe(x): return f"something: {x!r}"

@describe.register
def _(x: int): return f"an int: {x}"

@describe.register
def _(x: list): return f"a list of {len(x)} items"
```

**Template Method pattern.** A concrete method in the ABC defines the
*algorithm*, and abstract "hook" methods let subclasses fill in steps
(`notify()` calls `format()` then `send()`). It inverts control: the base class
calls *you*.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py) and run `python exercises.py` to check yourself.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Duck typing: `make_them_speak()` | 🟢 |
| 2 | Polymorphic shapes and `total_area()` | 🟢 |
| 3 | A `PaymentMethod` ABC | 🟢 |
| 4 | EAFP: `safe_speak()` | 🟡 |
| 5 | Template method: notifiers | 🟡 |
| 6 | A `Sequence` that gets methods for free | 🟡 |
| 7 | Structural ABC with `__subclasshook__` | 🔴 |
| 8 | `functools.singledispatch` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is duck typing?</b></summary>

Using an object based on the methods and attributes it has, rather than its
class. If an object has `.read()`, you can treat it like a file. Python checks
this at runtime, when the method is called.
</details>

<details>
<summary><b>Q2. What does an abstract base class give you that duck typing doesn't?</b></summary>

Enforcement and shared code. A subclass missing an abstract method can't be
instantiated, so the error appears early. The ABC documents the interface
explicitly and can provide concrete helper methods. It also enables meaningful
`isinstance` checks.
</details>

<details>
<summary><b>Q3. What is the difference between an ABC and a <code>Protocol</code>?</b></summary>

ABCs use nominal typing: classes opt in by inheriting or registering. Protocols use
structural typing: any class with matching methods satisfies the protocol, with no
inheritance needed. Protocols are mainly for static type checkers.
</details>

<details>
<summary><b>Q4. What is the difference between EAFP and LBYL?</b></summary>

LBYL ("look before you leap") checks conditions first (`if hasattr(...)`). EAFP
("easier to ask forgiveness than permission") tries the operation and catches the
exception. EAFP is idiomatic in Python: it supports duck typing and avoids race
conditions between the check and the use.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain polymorphism and duck typing with an example
- [ ] I can write an ABC with `@abstractmethod` and know when instantiation fails
- [ ] I can use a `collections.abc` base class to get methods for free
- [ ] I know when to prefer EAFP over type checks
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I wrote a `__subclasshook__` and a `singledispatch` function

---

## 📚 Further reading

- [`abc` - Abstract Base Classes](https://docs.python.org/3/library/abc.html)
- [`collections.abc` - container ABCs and their mixin methods](https://docs.python.org/3/library/collections.abc.html)
- [`typing.Protocol`](https://docs.python.org/3/library/typing.html#typing.Protocol) and [PEP 544](https://peps.python.org/pep-0544/)
- [`functools.singledispatch`](https://docs.python.org/3/library/functools.html#functools.singledispatch)
- [Glossary - duck typing](https://docs.python.org/3/glossary.html#term-duck-typing) and [EAFP](https://docs.python.org/3/glossary.html#term-EAFP)

---

[⬅️ Day 33](../Day-33-Inheritance/README.md) · [🏠 Course Home](../README.md) · [Day 35 ➡️](../Day-35-Magic-Methods/README.md)
