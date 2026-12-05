# Day 28 - Decorators

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~75 min · Level: 🟡 Intermediate → 🔴 Advanced

[⬅️ Day 27 - Iterators & Generators](../Day-27-Iterators-and-Generators/README.md) · [🏠 Course Home](../README.md) · [Day 29 - Context Managers ➡️](../Day-29-Context-Managers/README.md)

---

## 🎯 What you'll learn today

- Why "functions are objects" makes decorators possible
- Writing a decorator by hand, then with the `@` syntax
- Passing any arguments through with `*args` and `**kwargs`
- Why every decorator needs `functools.wraps`
- Decorators **with arguments** (`@retry(times=3)`)
- Practical decorators (timing, logging, caching, retrying), stacking order, and class-based decorators

---

## 📖 Lesson

### 1. Functions are objects

On Day 16 you saw that functions can be stored in variables, passed to other
functions and returned from functions. That's all a decorator needs:

```python
def greet():
    return "hello"

say = greet          # no brackets: the function itself, not its result
print(say())         # hello
```

### 2. A decorator is a function that wraps a function

A **decorator** takes a function and returns a new function (the *wrapper*)
that adds behaviour before and/or after calling the original:

```python
def announce(func):
    def wrapper():
        print("About to run", func.__name__)
        result = func()           # call the original
        print("Finished")
        return result
    return wrapper

def greet():
    return "hello"

greet = announce(greet)           # replace greet with the wrapped version
print(greet())
```

```
About to run greet
Finished
hello
```

### 3. The `@` syntax

`@announce` above a `def` is just shorthand for `greet = announce(greet)`:

```python
@announce
def greet():
    return "hello"
```

### 4. Wrapping any function: `*args` and `**kwargs`

The wrapper should accept **any** arguments and pass them on, and it must
**return** the result:

```python
def announce(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args} {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@announce
def add(a, b):
    return a + b

add(2, b=3)    # Calling add with (2,) {'b': 3}  ->  5
```

### 5. `functools.wraps`: keep the original's identity

Without help, the decorated function *becomes* `wrapper`. Its name and docstring
are lost, which breaks debugging, `help()` and documentation tools:

```python
print(add.__name__)    # wrapper   <- oops
```

Fix it with `@functools.wraps(func)` on the wrapper. **Always** do this:

```python
import functools

def announce(func):
    @functools.wraps(func)          # copies __name__, __doc__, etc. from func
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper
```

### 6. Practical decorators

```python
import time, functools

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:                                      # runs even if func raises
            print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
    return wrapper
```

Python ships some ready-made decorators: `@functools.lru_cache` / `@functools.cache`
(memoization, see Day 18), `@staticmethod`, `@classmethod` and `@property`
(Days 32 and 36), and `@dataclass` (Day 37).

### 7. Decorators with arguments

`@retry(times=3)` means "call `retry(times=3)`, then use what it returns as the
decorator". So you need **three** levels of functions:

```python
def retry(times):                      # 1. takes the settings
    def decorator(func):               # 2. takes the function
        @functools.wraps(func)
        def wrapper(*args, **kwargs):  # 3. runs on every call
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError:
                    if attempt == times:
                        raise
        return wrapper
    return decorator

@retry(times=3)
def fetch():
    ...
```

### 8. Stacking decorators

```python
@bold
@italic
def text():
    return "hi"
```

means `text = bold(italic(text))`. Decorators are **applied bottom-up** (the
closest to `def` first), so when called, `bold`'s wrapper runs **outermost**:
`<b><i>hi</i></b>`.

### 9. Class-based decorators

Any **callable** can be a decorator, including a class with `__call__`. That's
useful when the decorator needs to keep state. (Classes come on Day 31. The
lesson shows a preview.)

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting `return func(...)` in the wrapper | The decorated function always returns `None` | `return func(*args, **kwargs)` |
| Forgetting `return wrapper` | The decorated name becomes `None`: `TypeError: 'NoneType' object is not callable` | Return the wrapper from the decorator |
| Calling the function: `return wrapper()` | It runs once at definition time | Return `wrapper` without brackets |
| Skipping `functools.wraps` | Name, docstring and `help()` show `wrapper` | Always use `@functools.wraps(func)` |
| `@retry` instead of `@retry()` for a decorator with arguments | The function is passed as `times` and it breaks strangely | Use the brackets, or support both forms (see Exercise 7) |
| Wrapper only accepts `()` | `TypeError: wrapper() takes 0 positional arguments` | `def wrapper(*args, **kwargs)` |
| `lru_cache` on a function with list/dict arguments | `TypeError: unhashable type: 'list'` | Pass tuples, or cache on a hashable key |

---

## 🧠 Pro Corner

**Decorators run at definition time.** The decorator body runs once, when Python
executes the `def` (often at import time). Only the *wrapper* runs on every call.
That's why registration decorators work: Flask's `@app.route("/")` and pytest's
`@pytest.fixture` record the function in a registry the moment the module loads.

**Stacking order matters.** `@functools.cache` above `@timer` caches the timed
function, so cache hits print nothing. Swap them and every call is timed,
including instant cache hits. Authentication decorators must sit *outside*
caching ones, or one user's cached result can leak to another user.

**What `wraps` really does.** It copies `__module__`, `__name__`, `__qualname__`,
`__doc__`, `__dict__` and (3.12+) `__type_params__`, and it sets
`wrapper.__wrapped__ = func`. `inspect.signature()` follows `__wrapped__`, so
IDEs show the real parameters, and `inspect.unwrap(f)` recovers the original
(handy in tests).

**`lru_cache` internals.** The cache key is built from the positional and keyword
arguments (so `f(1, b=2)` and `f(1, 2)` are cached separately). Lookups are O(1)
dict operations, and `maxsize=None` (or `@cache`) disables eviction. Use
`f.cache_info()` and `f.cache_clear()`. Caching an instance method keeps `self`
alive forever (a memory leak). Use `functools.cached_property` or a per-instance
cache instead.

**Decorator factories with optional arguments.** The trick for supporting both
`@register` and `@register("name")` is to check whether the first argument is
callable. Python 3.9's relaxed grammar (PEP 614) also allows any expression after
`@`, such as `@buttons[0].on_click`.

**Class decorators** take a *class* and return a (usually the same) class:
`@dataclass`, `@functools.total_ordering` and `@enum.unique` all work this way.

**`functools.singledispatch`** builds a function that picks its implementation
by the type of the first argument, a decorator-driven form of overloading.

**Typing decorators.** To keep type checkers happy, annotate with
`ParamSpec`/`TypeVar` (3.10+): `def timer(func: Callable[P, R]) -> Callable[P, R]`.
See Day 39.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | `@shout`: uppercase the result | 🟢 |
| 2 | `@count_calls`: count how often a function runs | 🟢 |
| 3 | `@logged` with `functools.wraps` | 🟢 |
| 4 | `@repeat(n)`: a decorator with arguments | 🟡 |
| 5 | `@memoize` by hand | 🟡 |
| 6 | `@retry(times, exceptions)` | 🟡 |
| 7 | `@register` with or without a name | 🔴 |
| 8 | `@rate_limit` with an injectable clock | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is a decorator?</b></summary>

A callable that takes a function (or class) and returns a replacement, usually a
wrapper that adds behaviour around the original. `@d` above `def f` is syntactic
sugar for `f = d(f)`. It runs once, at definition time.
</details>

<details>
<summary><b>Q2. Why use <code>functools.wraps</code>?</b></summary>

Without it the wrapper replaces the original's metadata: `__name__`, `__doc__`,
`__module__` and `__qualname__`. That breaks debugging, logging, documentation
and introspection. `wraps` copies the metadata and sets `__wrapped__` so tools
like `inspect.signature` can see the original.
</details>

<details>
<summary><b>Q3. How do you write a decorator that takes arguments?</b></summary>

Add one more level: an outer function receives the arguments and returns the
actual decorator, which receives the function and returns the wrapper.
`@retry(3)` evaluates `retry(3)` first, then applies the result to the function.
</details>

<details>
<summary><b>Q4. In what order are stacked decorators applied and executed?</b></summary>

They are applied bottom-up: the decorator nearest `def` wraps first. At call
time, the outermost (top) wrapper runs first and the calls go inward. The code
after each inner call then runs in reverse order on the way back out.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can write a decorator by hand and with `@`
- [ ] My wrappers accept `*args, **kwargs` and return the result
- [ ] I always use `functools.wraps`
- [ ] I can write a decorator that takes arguments
- [ ] I can predict the order of stacked decorators
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [Glossary: decorator](https://docs.python.org/3/glossary.html#term-decorator)
- [`functools` - `wraps`, `lru_cache`, `cache`, `singledispatch`](https://docs.python.org/3/library/functools.html)
- [PEP 318 - Decorators for functions and methods](https://peps.python.org/pep-0318/)
- [PEP 614 - Relaxing grammar restrictions on decorators](https://peps.python.org/pep-0614/)

---

[⬅️ Day 27](../Day-27-Iterators-and-Generators/README.md) · [🏠 Course Home](../README.md) · [Day 29 ➡️](../Day-29-Context-Managers/README.md)
