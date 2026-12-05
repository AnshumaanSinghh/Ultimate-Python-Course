# Day 29 - Context Managers

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 28 - Decorators](../Day-28-Decorators/README.md) · [🏠 Course Home](../README.md) · [Day 30 - Project: Expense Tracker ➡️](../Day-30-Project-Expense-Tracker/README.md)

---

## 🎯 What you'll learn today

- What the `with` statement really does (and why it beats `try`/`finally`)
- Writing context managers the easy way with `@contextlib.contextmanager`
- Writing them as classes with `__enter__` and `__exit__`
- Handling, and optionally suppressing, exceptions inside a context manager
- Handy tools from `contextlib`: `suppress`, `redirect_stdout`, `nullcontext`, `ExitStack`
- Using several context managers in one `with`

---

## 📖 Lesson

### 1. The problem: cleaning up

Many resources must be **released** when you're done: files must be closed,
locks released, database transactions committed or rolled back. Forgetting, or
crashing before you get there, causes leaks and corrupted data.

```python
file = open("notes.txt", "w", encoding="utf-8")
file.write("hello")
# if anything above raises an error, close() never runs!
file.close()
```

The safe version uses `try`/`finally`:

```python
file = open("notes.txt", "w", encoding="utf-8")
try:
    file.write("hello")
finally:
    file.close()        # ALWAYS runs, error or not
```

### 2. `with`: cleanup built in

A **context manager** packages the setup and the cleanup. The `with` statement
guarantees the cleanup runs, even if an exception happens or you `return` early:

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("hello")
# the file is closed here - guaranteed
```

Behind the scenes, `with` calls two special methods:

1. `__enter__()` runs at the start. Its return value goes into the `as` variable.
2. `__exit__(exc_type, exc_value, traceback)` runs at the end, **always**.

### 3. The easy way: `@contextmanager`

Write a **generator** (Day 27) with exactly one `yield`. Everything before the
`yield` is the setup, the yielded value goes to `as`, and everything after is the
cleanup. Put the cleanup in `finally` so it runs even on errors:

```python
from contextlib import contextmanager

@contextmanager
def tag(name):
    print(f"<{name}>")       # setup
    try:
        yield                # the body of the with-block runs here
    finally:
        print(f"</{name}>")  # cleanup

with tag("p"):
    print("Hello")
```

```
<p>
Hello
</p>
```

### 4. The class way: `__enter__` and `__exit__`

Any object with these two methods is a context manager. (Classes are covered
properly on Day 31. For now, `self` is "this object" and `__init__` sets it up.)

```python
import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self                      # becomes the `as` variable

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        return False                     # don't hide exceptions

with Timer() as t:
    sum(range(1_000_000))
print(f"took {t.elapsed:.4f}s")
```

### 5. Exceptions inside `with`

If the body raises, Python passes the exception details to `__exit__`:

| Argument | No error | Error |
|----------|----------|-------|
| `exc_type` | `None` | e.g. `ValueError` |
| `exc_value` | `None` | the exception object |
| `traceback` | `None` | the traceback object |

If `__exit__` returns **`True`**, the exception is **suppressed** (swallowed).
Return `False` or `None` to let it propagate. Suppress only what you mean to!

### 6. `contextlib` goodies

```python
from contextlib import suppress, redirect_stdout, nullcontext, ExitStack
import io, os

with suppress(FileNotFoundError):      # "ignore this specific error"
    os.remove("maybe_missing.tmp")

buffer = io.StringIO()
with redirect_stdout(buffer):          # capture print() output
    print("captured!")
print(buffer.getvalue())               # 'captured!\n'

with nullcontext("value") as v:        # a do-nothing manager (useful as a placeholder)
    print(v)

with ExitStack() as stack:             # enter a VARIABLE number of managers
    files = [stack.enter_context(open(p, encoding="utf-8")) for p in paths]
```

### 7. Several managers in one `with`

```python
with open("in.txt", encoding="utf-8") as src, open("out.txt", "w", encoding="utf-8") as dst:
    dst.write(src.read())

# Python 3.10+: brackets let you split long lists over lines
with (
    open("in.txt", encoding="utf-8") as src,
    open("out.txt", "w", encoding="utf-8") as dst,
):
    ...
```

They're entered left to right and exited in **reverse** order.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `@contextmanager` cleanup without `try`/`finally` | Cleanup is skipped when the body raises | Wrap the `yield` in `try:` ... `finally:` |
| Yielding twice in a `@contextmanager` | `RuntimeError: generator didn't stop` | Exactly one `yield` |
| `__exit__` returning `True` by accident | Real errors vanish silently | Return `False`/`None` unless suppressing on purpose |
| Using a resource after the `with` block | `ValueError: I/O operation on closed file` | Do the work inside the block |
| `with suppress(Exception):` around lots of code | Hides bugs | Suppress specific exceptions around one line |
| Forgetting that `__enter__`'s return value is what `as` gets | `as` variable is `None` | `return self` (or the resource) from `__enter__` |

---

## 🧠 Pro Corner

**What `with` compiles to.** Roughly:

```python
manager = EXPR
value = type(manager).__enter__(manager)
try:
    BODY
except BaseException as exc:
    if not type(manager).__exit__(manager, type(exc), exc, exc.__traceback__):
        raise
else:
    type(manager).__exit__(manager, None, None, None)
```

Note that the methods are looked up on the **type**, not the instance (PEP 343).

**`@contextmanager` internals.** The decorator wraps your generator in a
`_GeneratorContextManager`. `__enter__` calls `next()`. On a clean exit,
`__exit__` calls `next()` again and expects `StopIteration`. On an error it calls
`gen.throw(exc)` at the `yield`, which is why `try/except` around `yield` can
handle or suppress errors. Swallowing the error (not re-raising) suppresses it.

**Context managers as decorators.** `@contextmanager` objects inherit from
`contextlib.ContextDecorator`, so you can write `@tag("div")` above a function
to wrap every call. Subclass `ContextDecorator` to do the same with class-based
managers.

**`ExitStack` is the power tool.** It manages a dynamic number of resources and
guarantees LIFO cleanup even if entering resource #7 fails. It also offers
`stack.callback(func, *args)` for arbitrary cleanup functions, and
`stack.pop_all()` to transfer ownership out of a `with` block. That's the classic
pattern for "open everything or nothing".

**Reusable vs reentrant.** Most managers are single-use. A file can't be
re-entered after closing. `threading.RLock` is *reentrant* (it can be nested in
the same thread), while `threading.Lock` would deadlock.

**More context managers in the stdlib:** `threading.Lock`,
`decimal.localcontext()`, `tempfile.TemporaryDirectory()`,
`unittest.mock.patch()`, `sqlite3` connections (which manage transactions, not
closing, see Day 47), `os.scandir()`, `zipfile.ZipFile`, and `contextlib.chdir()`
(3.11+).

**Async.** `async with` uses `__aenter__`/`__aexit__`, and
`contextlib.asynccontextmanager` is the async twin of `@contextmanager` (Day 45).

**Exception groups (3.11+).** `__exit__` still receives a single exception. With
`except*`, an `ExceptionGroup` can arrive. Be careful when matching types with
`issubclass`.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Read the first line safely | 🟢 |
| 2 | An HTML `tag` context manager | 🟢 |
| 3 | Safe division with `suppress` | 🟢 |
| 4 | Capture printed output | 🟡 |
| 5 | Temporarily change a dict value | 🟡 |
| 6 | A `Timer` class | 🟡 |
| 7 | Your own `Suppress` class | 🔴 |
| 8 | Combine many managers with `ExitStack` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is a context manager?</b></summary>

An object that defines setup and teardown for a block of code via
`__enter__` and `__exit__`. The `with` statement calls `__enter__` on entry and
guarantees `__exit__` on exit, whether the block finishes normally, returns,
breaks or raises.
</details>

<details>
<summary><b>Q2. How can a context manager suppress an exception?</b></summary>

By returning a truthy value from `__exit__`. In a `@contextmanager` generator,
catch the exception around the `yield` and don't re-raise it. `contextlib.suppress`
does this for the exception types you list.
</details>

<details>
<summary><b>Q3. When would you use <code>contextlib.ExitStack</code>?</b></summary>

When the number of resources is only known at runtime (e.g. opening N files),
when resources are entered conditionally, or when you need to register arbitrary
cleanup callbacks. It guarantees that everything entered so far is cleaned up in
reverse order, even if a later entry fails.
</details>

<details>
<summary><b>Q4. <code>@contextmanager</code> or a class: when do you use each?</b></summary>

`@contextmanager` is shorter and great for simple setup/teardown. A class is
better when the manager needs state or methods that callers use (like
`timer.elapsed`), must be reusable, or needs fine-grained exception handling.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain what `with` does in terms of `__enter__`/`__exit__`
- [ ] I can write a context manager with `@contextmanager` (with `try`/`finally`)
- [ ] I can write a class-based context manager
- [ ] I know how returning `True` from `__exit__` suppresses exceptions
- [ ] I can use `suppress`, `redirect_stdout` and `ExitStack`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [The `with` statement](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement)
- [Context manager types](https://docs.python.org/3/library/stdtypes.html#typecontextmanager)
- [`contextlib` - utilities for with-statement contexts](https://docs.python.org/3/library/contextlib.html)
- [PEP 343 - The "with" statement](https://peps.python.org/pep-0343/)

---

[⬅️ Day 28](../Day-28-Decorators/README.md) · [🏠 Course Home](../README.md) · [Day 30 ➡️](../Day-30-Project-Expense-Tracker/README.md)
