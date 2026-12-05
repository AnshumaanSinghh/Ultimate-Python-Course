# Day 39 - Type Hints

> **Phase 5 - Professional Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 38 - Project: Library Management](../Day-38-Project-Library-Management/README.md) · [🏠 Course Home](../README.md) · [Day 40 - Virtual Environments & Packaging ➡️](../Day-40-Virtual-Environments-and-Packaging/README.md)

---

## 🎯 What you'll learn today

- What type hints are, and why Python **doesn't** enforce them
- Annotating variables, parameters, return values and collections
- Optional values and unions (`int | None`), `Any` vs `object`, type aliases
- `Callable`, `TypedDict`, generics with `TypeVar`, and `Protocol`
- `Literal`, `Final` and `NewType`
- Checking your code with **mypy**, and reading hints at runtime

---

## 📖 Lesson

### 1. What type hints are (and aren't)

A **type hint** says what type a value is expected to be:

```python
def greet(name: str, excited: bool = False) -> str:
    return f"Hello, {name}{'!' if excited else '.'}"
```

`name: str` annotates a parameter, and `-> str` annotates the return value.

Python **ignores** hints when it runs your code. `greet(42)` runs without an error. Hints
are for **tools**:

- 🖊️ your editor uses them for autocompletion and to underline mistakes
- 🔍 type checkers such as **mypy** and **pyright** find bugs *without running the code*
- 📖 people read them as documentation that can't go out of date

```bash
pip install mypy
mypy greet.py
```

```
greet.py:5: error: Argument 1 to "greet" has incompatible type "int"; expected "str"
```

### 2. Variables

```python
age: int = 30           # usually unnecessary - the checker infers int
scores: list[int] = []  # useful: an empty list's contents can't be inferred
```

### 3. Collections

Since Python 3.9, use the built-in types with square brackets:

| Hint | Means |
|------|-------|
| `list[str]` | a list of strings |
| `dict[str, int]` | str keys, int values |
| `tuple[float, float]` | exactly two floats |
| `tuple[int, ...]` | any number of ints |
| `set[str]` | a set of strings |

For **parameters**, prefer general types from `collections.abc`: `Sequence[str]`
accepts lists *and* tuples, and `Iterable[str]` accepts anything you can loop over.

### 4. Optional values and unions

```python
def find_age(name: str) -> int | None:    # Python 3.10+
    return ages.get(name)

age = find_age("Zed")
if age is not None:      # "narrowing": after this check the checker knows age is int
    print(age + 1)
```

Older code writes `Optional[int]` (the same as `int | None`) and `Union[int, str]`.

### 5. `Any`, `object` and aliases

- `Any` switches checking **off** for that value.
- `object` accepts anything, but only lets you use what *every* object supports. It's the safer choice.
- A **type alias** names a long type: `Matrix: TypeAlias = list[list[float]]`.

### 6. `Callable`

```python
from collections.abc import Callable

def apply(operation: Callable[[int, int], int], a: int, b: int) -> int:
    return operation(a, b)
```

### 7. `TypedDict`

Describes the *shape* of a dict (great for JSON). It's still a plain dict at runtime:

```python
from typing import TypedDict

class User(TypedDict):
    id: int
    name: str

user: User = {"id": 1, "name": "Ana"}
```

### 8. Generics with `TypeVar`

```python
from typing import TypeVar, Generic

T = TypeVar("T")

def first(items: Sequence[T]) -> T:   # list[int] in -> int out
    return items[0]

class Stack(Generic[T]):
    def push(self, item: T) -> None: ...
    def pop(self) -> T: ...

numbers: Stack[int] = Stack()
```

### 9. `Protocol`: duck typing, checked

A `Protocol` lists the methods a type must *have*. Any class with those methods
fits, with no inheritance needed:

```python
from typing import Protocol, runtime_checkable

@runtime_checkable
class Drawable(Protocol):
    def draw(self) -> str: ...

class Circle:                 # doesn't inherit from Drawable
    def draw(self) -> str:
        return "()"

isinstance(Circle(), Drawable)   # True
```

### 10. `Literal`, `Final`, `NewType`

```python
def set_mode(mode: Literal["r", "w", "a"]) -> None: ...   # only these values
MAX_USERS: Final = 100                                     # must not be reassigned
UserId = NewType("UserId", int)                            # a distinct int for the checker
```

### 11. Checking types

| Tool | What it does |
|------|--------------|
| `mypy file.py` | The original static type checker. Add `--strict` for maximum rigour. |
| `pyright` / Pylance | Fast checker built into VS Code |
| `reveal_type(x)` | Ask the checker what type it inferred (it prints during checking) |
| `typing.get_type_hints(f)` | Read hints **at runtime** (used by libraries like pydantic) |

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Expecting Python to reject wrong types | Nothing happens at runtime | Run mypy/pyright, or validate explicitly |
| `def f(x: int = None)` | Checkers flag it: `None` isn't an `int` | `def f(x: int \| None = None)` |
| `list[int]` on Python 3.8 | `TypeError: 'type' object is not subscriptable` | Use 3.9+ or `typing.List` / `from __future__ import annotations` |
| Annotating everything with `Any` | No bugs caught at all | Use specific types, or `object` |
| Using a forward reference before its class exists | `NameError` | Quote it `"Node"` or add `from __future__ import annotations` |
| Parameter typed `list[float]` when you only read it | Callers with tuples get errors | Accept `Sequence[float]` or `Iterable[float]` |

---

## 🧠 Pro Corner

**Gradual typing.** Python's typing is *gradual*: unannotated code is treated as
`Any`, so you can add hints one module at a time. A common path: start with
`mypy` defaults, then enable `--disallow-untyped-defs` per package, and finally
`--strict`. Configure it in `pyproject.toml`:

```toml
[tool.mypy]
python_version = "3.10"
strict = true
warn_unreachable = true
```

**`from __future__ import annotations` (PEP 563)** stores every annotation as a
string and evaluates it lazily. This allows forward references without quotes and
avoids import-time cost. Libraries that read hints at runtime must call
`typing.get_type_hints()`, which evaluates those strings. Python 3.14 makes lazy
annotations the default (PEP 649/749).

**`TYPE_CHECKING`** is `False` at runtime and `True` for checkers. Put imports
needed *only* for hints under `if TYPE_CHECKING:` to break circular imports and
skip heavy modules.

**Variance.** `list[T]` is **invariant**: `list[bool]` is *not* a `list[int]`, even
though `bool` subclasses `int`, because a function could append `5` to your bool
list. Read-only `Sequence[T]` is **covariant**, so `Sequence[bool]` fits
`Sequence[int]`. Callable parameters are **contravariant**. Declare variance with
`TypeVar("T_co", covariant=True)`. Python 3.12+ infers it for the new `class Box[T]:` syntax.

**`ParamSpec` (3.10+)** lets decorators keep the wrapped function's signature:
`def logged(f: Callable[P, R]) -> Callable[P, R]`. Without it, decorated
functions become `Callable[..., Any]` and lose all checking.

**Other tools worth knowing:**

| Tool | Use |
|------|-----|
| `@overload` | Different return types depending on argument types |
| `TypeGuard` (3.10) / `TypeIs` (3.13) | Custom narrowing functions (`def is_str_list(x) -> TypeGuard[list[str]]`) |
| `cast(T, x)` | Tell the checker "trust me" (no runtime effect) |
| `Self` (3.11) | Methods returning their own class (fluent APIs). On 3.10 use `typing_extensions` |
| `@override` (3.12) | Checker verifies you really are overriding a parent method |
| `Annotated[int, ...]` | Attach metadata (pydantic and FastAPI use it for validation rules) |
| `typing_extensions` | Backports of new typing features to older Pythons |

**Static vs runtime checking.** Static checkers prove things about *your* code.
Runtime validators (pydantic, attrs validators, typeguard) protect against bad
*input* from outside: JSON, forms, config files. Production code often uses both:
mypy in CI, and pydantic at API boundaries.

**Protocols vs ABCs.** ABCs (Day 34) are *nominal*: classes must inherit and
are checked at instantiation. Protocols are *structural*: any matching class fits,
even third-party classes you can't modify. `@runtime_checkable` `isinstance` checks
only verify that the method **names** exist.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each stub **with type hints**, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Annotate a function | 🟢 |
| 2 | Maybe a number (`float \| None`) | 🟢 |
| 3 | Typed collections (`dict[str, int]`) | 🟢 |
| 4 | `TypedDict` | 🟡 |
| 5 | A generic function with `TypeVar` | 🟡 |
| 6 | `Callable` | 🟡 |
| 7 | `Protocol` and structural typing | 🔴 |
| 8 | Enforce hints at runtime with a decorator | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. Does Python enforce type hints? Then what are they for?</b></summary>

No. CPython stores them in `__annotations__` and otherwise ignores them. They
power static checkers (mypy, pyright), editor tooling, documentation, and
runtime libraries that *choose* to read them (pydantic, FastAPI, dataclasses use
the annotations to find fields).
</details>

<details>
<summary><b>Q2. What's the difference between <code>Any</code> and <code>object</code>?</b></summary>

Both accept every value. `Any` is compatible with everything **in both
directions**, so you can call any method on it and pass it anywhere. It disables checking.
`object` only allows operations every object supports, so the checker makes you
narrow it (with `isinstance`) before doing anything specific.
</details>

<details>
<summary><b>Q3. Protocol vs abstract base class?</b></summary>

An ABC uses nominal subtyping: a class must inherit from it. A Protocol uses
structural subtyping: any class with matching methods is compatible, even
without knowing the protocol exists. Use Protocols for loose coupling and for
types you don't control. Use ABCs when you want shared implementation or
enforcement at instantiation.
</details>

<details>
<summary><b>Q4. Why is <code>list[int]</code> not compatible with <code>list[float]</code>?</b></summary>

Lists are mutable, so they're invariant. A function accepting `list[float]` may append
`1.5`, which would corrupt a `list[int]`. If the function only reads, annotate
the parameter as `Sequence[float]`, which is covariant, and `list[int]` is then accepted.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can annotate parameters, return values and collections
- [ ] I use `X | None` for values that might be missing, and narrow before using them
- [ ] I can write a generic function with `TypeVar`
- [ ] I can explain the difference between a `Protocol` and an ABC
- [ ] I installed mypy and ran it on a file
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [`typing`: Support for type hints](https://docs.python.org/3/library/typing.html)
- [Static typing with Python (typing.python.org)](https://typing.python.org/en/latest/)
- [mypy documentation](https://mypy.readthedocs.io/)
- [PEP 484 - Type Hints](https://peps.python.org/pep-0484/)
- [PEP 544 - Protocols](https://peps.python.org/pep-0544/)
- [PEP 604 - `X | Y` union syntax](https://peps.python.org/pep-0604/)

---

[⬅️ Day 38](../Day-38-Project-Library-Management/README.md) · [🏠 Course Home](../README.md) · [Day 40 ➡️](../Day-40-Virtual-Environments-and-Packaging/README.md)
