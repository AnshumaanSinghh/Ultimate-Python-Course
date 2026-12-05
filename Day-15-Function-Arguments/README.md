# Day 15 - Function Arguments

> **Phase 2 - Data Structures & Functions** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 14 - Functions Basics](../Day-14-Functions-Basics/README.md) · [🏠 Course Home](../README.md) · [Day 16 - Scope & Closures ➡️](../Day-16-Scope-and-Closures/README.md)

---

## 🎯 What you'll learn today

- **Positional** vs **keyword** arguments
- **Default** parameter values
- `*args`: accept any number of positional arguments
- `**kwargs`: accept any number of keyword arguments
- **Unpacking** lists and dicts into a call with `*` and `**`
- **Keyword-only** (`*`) and **positional-only** (`/`) parameters
- The **mutable default argument trap**, and how to avoid it

---

## 📖 Lesson

### 1. Positional vs keyword arguments

```python
def describe_pet(animal, name):
    return f"{name} the {animal}"

describe_pet("cat", "Tom")              # positional: matched by ORDER
describe_pet(name="Tom", animal="cat")  # keyword: matched by NAME, order doesn't matter
describe_pet("cat", name="Tom")         # mixed: positional ones must come FIRST
# describe_pet(animal="cat", "Tom")     # SyntaxError: positional argument follows keyword argument
```

Keyword arguments make calls **self-documenting**. Compare `connect("db", 5432, True)`
with `connect("db", port=5432, use_ssl=True)`.

### 2. Default values

Give a parameter a default with `=`. The caller can then leave it out:

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Ana")                    # 'Hello, Ana!'
greet("Ana", "Hi")              # 'Hi, Ana!'
greet("Ana", greeting="Hey")    # 'Hey, Ana!'
```

Parameters **with** defaults must come **after** parameters without them:
`def f(a=1, b)` is a `SyntaxError`.

### 3. `*args`: any number of positional arguments

A parameter starting with `*` collects all **extra positional** arguments into a
**tuple**:

```python
def total(*numbers):
    print(numbers)              # a tuple
    return sum(numbers)

total(1, 2, 3)                  # prints (1, 2, 3), returns 6
total()                         # prints (), returns 0
```

The name `args` is just a convention. The `*` is what matters.

### 4. `**kwargs`: any number of keyword arguments

A parameter starting with `**` collects all **extra keyword** arguments into a
**dict**:

```python
def build_profile(name, **details):
    profile = {"name": name}
    profile.update(details)
    return profile

build_profile("Ana", age=28, city="Lisbon")
# {'name': 'Ana', 'age': 28, 'city': 'Lisbon'}
```

### 5. Unpacking into a call

The same symbols work the other way round when **calling** a function: `*` spreads
a sequence into positional arguments, and `**` spreads a dict into keyword arguments.

```python
def volume(length, width, height):
    return length * width * height

dims = [2, 3, 4]
volume(*dims)                   # same as volume(2, 3, 4) -> 24

options = {"width": 3, "height": 4}
volume(2, **options)            # same as volume(2, width=3, height=4) -> 24
```

### 6. Keyword-only and positional-only parameters

Everything **after a bare `*`** (or after `*args`) must be passed **by keyword**:

```python
def format_price(amount, *, currency="USD", decimals=2):
    return f"{amount:.{decimals}f} {currency}"

format_price(9.5, currency="EUR")     # '9.50 EUR'
# format_price(9.5, "EUR")            # TypeError: takes 1 positional argument but 2 were given
```

This stops confusing calls like `format_price(9.5, "EUR", 0)`. Each option must be named.

Everything **before a `/`** must be passed **by position** (Python 3.8+):

```python
def square(number, /):
    return number * number

square(4)                       # 16
# square(number=4)              # TypeError: got some positional-only arguments passed as keyword
```

Use `/` when the parameter name is meaningless to callers, or when you might rename it
later. Many built-ins work this way: `len(obj=[1])` is an error.

### 7. The full order

```python
def f(pos_only, /, normal, *args, kw_only, **kwargs):
    ...
```

| Part | How it can be passed |
|------|----------------------|
| before `/` | position only |
| between `/` and `*` | position **or** keyword |
| `*args` | extra positional arguments, as a tuple |
| after `*` / `*args` | keyword only |
| `**kwargs` | extra keyword arguments, as a dict |

### 8. The mutable default trap ⚠️

Default values are created **once**, when the `def` line runs, not every time the
function is called. A mutable default (list, dict, set) is therefore **shared** between
calls:

```python
def add_item(item, cart=[]):    # 🚫 one list, shared forever
    cart.append(item)
    return cart

add_item("apple")               # ['apple']
add_item("bread")               # ['apple', 'bread']  <- surprise!
```

The fix is to use `None` as the default and create a new list inside:

```python
def add_item(item, cart=None):  # ✅
    if cart is None:
        cart = []
    cart.append(item)
    return cart
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `def f(items=[])` | The list is shared between calls | `def f(items=None)` and `if items is None: items = []` |
| `def f(a=1, b)` | `SyntaxError: non-default argument follows default argument` | Put required parameters first |
| `f(x=1, 2)` | `SyntaxError: positional argument follows keyword argument` | Positional arguments go first |
| `f(1, a=1)` when `a` is the first parameter | `TypeError: got multiple values for argument 'a'` | Pass each parameter once |
| `total([1, 2, 3])` with `def total(*numbers)` | `numbers` is `([1, 2, 3],)`: one list inside a tuple | Call `total(*[1, 2, 3])` |
| `if cart == None` | Works, but isn't idiomatic | `if cart is None` (`None` is a singleton) |
| Using `*args`/`**kwargs` everywhere | Callers can't tell which arguments are valid | Prefer explicit parameters. Use `*args`/`**kwargs` when you really need flexibility. |

---

## 🧠 Pro Corner

**Defaults live on the function object.** They're evaluated once at definition time
and stored in `func.__defaults__` (positional) and `func.__kwdefaults__`
(keyword-only). That's the root of the mutable-default trap, and you can inspect it:

```python
def add_item(item, cart=[]):
    cart.append(item)
    return cart

add_item("a"); add_item("b")
print(add_item.__defaults__)    # (['a', 'b'],)
```

The trap is occasionally used *on purpose* as a cheap cache, but `functools.lru_cache`
(Day 18) is clearer.

**Sentinels when `None` is a valid value.** If callers may legitimately pass `None`,
use a private sentinel object to detect "not given":

```python
_MISSING = object()

def get(key, default=_MISSING):
    if default is _MISSING:
        ...   # caller didn't pass a default
```

**Introspecting signatures.** `inspect.signature(func)` returns a `Signature` object
that lists each parameter with its `kind` (`POSITIONAL_ONLY`, `POSITIONAL_OR_KEYWORD`,
`VAR_POSITIONAL`, `KEYWORD_ONLY`, `VAR_KEYWORD`), default and annotation. Frameworks
like FastAPI and pytest use it to decide what to pass to your functions. `sig.bind(...)`
checks whether a call would be valid without making it.

**Forwarding arguments.** `*args, **kwargs` lets a wrapper pass everything through
untouched. This is the backbone of decorators (Day 28):

```python
def logged(func):
    def wrapper(*args, **kwargs):
        print("calling", func.__name__, args, kwargs)
        return func(*args, **kwargs)
    return wrapper
```

**Why keyword-only booleans?** `sort(data, True)` is unreadable. `sort(data, reverse=True)`
isn't. Making flags keyword-only (`def sort(data, *, reverse=False)`) forces readable
call sites, which is why `sorted()`'s `key` and `reverse` are keyword-only.

**Positional-only enables API evolution.** If a parameter is positional-only, you can
rename it without breaking callers. It also lets `**kwargs` accept a key with the same
name: `def f(name, /, **kwargs)` can be called as `f("x", name="y")`.

**Performance note.** Calls with only positional arguments are slightly faster than
keyword calls, and `*`/`**` unpacking builds temporary tuples and dicts. This matters
only in very hot loops. Readability wins everywhere else.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | `make_greeting` with a default | 🟢 |
| 2 | `power` with a default exponent | 🟢 |
| 3 | `total(*numbers)` | 🟢 |
| 4 | `build_profile(name, **details)` | 🟢 |
| 5 | `format_price` with keyword-only options | 🟡 |
| 6 | Fix the mutable default trap | 🟡 |
| 7 | `merge_settings(*dicts, **overrides)` | 🟡 |
| 8 | Build your own `partial` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What are <code>*args</code> and <code>**kwargs</code>?</b></summary>

In a function **definition**, `*args` collects extra positional arguments into a tuple
and `**kwargs` collects extra keyword arguments into a dict. In a function **call**,
`*seq` and `**mapping` do the reverse: they unpack a sequence or dict into separate
arguments.
</details>

<details>
<summary><b>Q2. Why is <code>def f(x=[])</code> dangerous?</b></summary>

Default values are evaluated once, when the function is defined, so every call that
relies on the default shares the same list. Mutations persist between calls. Use
`None` as the default and create a fresh list inside the function.
</details>

<details>
<summary><b>Q3. What do <code>/</code> and <code>*</code> mean in a parameter list?</b></summary>

Parameters before `/` are positional-only (they can't be passed by name). Parameters
after `*` (or after `*args`) are keyword-only (they must be passed by name). Both
help you design clearer, more stable APIs.
</details>

<details>
<summary><b>Q4. In what order must parameters be declared?</b></summary>

`positional-only, /, positional-or-keyword, *args, keyword-only, **kwargs`. Within the
positional groups, parameters without defaults come before those with defaults.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can call a function with positional and keyword arguments
- [ ] I can give parameters default values
- [ ] I can write functions with `*args` and `**kwargs`, and unpack with `*` and `**`
- [ ] I can explain the mutable default trap and fix it with `None`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I built my own `partial` and explored `inspect.signature`

---

## 📚 Further reading

- [Tutorial - More on defining functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)
- [Tutorial - Special parameters (`/` and `*`)](https://docs.python.org/3/tutorial/controlflow.html#special-parameters)
- [PEP 570 - Positional-only parameters](https://peps.python.org/pep-0570/)
- [PEP 3102 - Keyword-only arguments](https://peps.python.org/pep-3102/)
- [`inspect.signature`](https://docs.python.org/3/library/inspect.html#inspect.signature)
- [`functools.partial`](https://docs.python.org/3/library/functools.html#functools.partial)

---

[⬅️ Day 14](../Day-14-Functions-Basics/README.md) · [🏠 Course Home](../README.md) · [Day 16 ➡️](../Day-16-Scope-and-Closures/README.md)
