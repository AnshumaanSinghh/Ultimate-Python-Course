# Day 43 - Clean Code & PEP 8

> **Phase 5 - Professional Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 42 - Debugging & Logging](../Day-42-Debugging-and-Logging/README.md) · [🏠 Course Home](../README.md) · [Day 44 - Concurrency: Threads & Processes ➡️](../Day-44-Concurrency-Threads-and-Processes/README.md)

---

## 🎯 What you'll learn today

- Why readable code matters more than clever code
- The **Zen of Python** and the **PEP 8** style guide
- Naming conventions, and how to choose good names
- Writing **docstrings** (PEP 257)
- **Refactoring** a messy function step by step without changing its behaviour
- Pythonic idioms, clean functions, and tools that enforce style for you (**ruff**, **black**)

---

## 📖 Lesson

### 1. Why clean code?

> "Code is read much more often than it is written." (Guido van Rossum)

You write a line once and read it many times while debugging, reviewing and extending
it. Clean code is easy to **read**, easy to **change**, and hard to **break**.

### 2. The Zen of Python

Run `python -c "import this"`. A few favourites:

```
Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Flat is better than nested.
Readability counts.
Errors should never pass silently.
```

### 3. PEP 8 layout

| Topic | Rule |
|-------|------|
| Indentation | 4 spaces, never tabs |
| Line length | 79 characters (many teams choose 88 or 100, so pick one and be consistent) |
| Blank lines | 2 around top-level functions and classes, 1 between methods |
| Imports | At the top, one per line, grouped: standard library / third-party / local |
| Whitespace | `x = 1`, `f(a, b)`, `items[1:3]`, not `x=1`, `f( a,b )` |
| Comparisons | `if x is None`, `if not items`, not `== None`, `len(items) == 0` |

```python
# ❌ Before
import os,sys
def Calc( a,b ):
  if a==None: return b
  return a+b

# ✅ After
import os
import sys


def add(a, b):
    if a is None:
        return b
    return a + b
```

### 4. Naming

| Style | Used for | Example |
|-------|----------|---------|
| `snake_case` | variables, functions, methods, modules | `total_price`, `send_email()` |
| `PascalCase` | classes, exceptions | `ShoppingCart`, `PaymentError` |
| `UPPER_CASE` | constants | `MAX_RETRIES = 3` |
| `_leading_underscore` | internal ("don't use from outside") | `_cache` |
| `__dunder__` | Python's special methods only | `__init__` |

Good names answer "what is this?" without a comment: `SECONDS_PER_DAY = 86_400`
beats `d = 86400`. Booleans read like questions (`is_valid`, `has_stock`), and functions
are verbs (`calculate_total`, `send_invoice`).

### 5. Docstrings (PEP 257)

```python
def shipping_cost(weight_kg: float, express: bool = False) -> float:
    """Return the shipping cost in dollars for a parcel.

    Args:
        weight_kg: Parcel weight in kilograms. Must be positive.
        express: Use next-day delivery (costs double).

    Returns:
        The cost, rounded to cents.

    Raises:
        ValueError: If weight_kg is not positive.
    """
```

Use triple double quotes and a one-line summary ending in a period. Then add a blank line and
the details. Docstrings say **what** and **why**. Comments inside the code explain the
tricky **how**.

### 6. Refactoring step by step

**Refactoring** means improving the structure of code **without changing what it does**.

```python
# BEFORE - what does this even do?
def calc(d, t):
    r = []
    for i in range(len(d)):
        if d[i]["status"] == "paid":
            if d[i]["amount"] > 100:
                x = d[i]["amount"] * 0.9
            else:
                x = d[i]["amount"]
            if t == True:
                x = x * 1.2
            r.append(round(x, 2))
        else:
            pass
    return r
```

1. **Rename** things: `d` → `orders`, `t` → `include_tax`, `x` → `price`. Loop over items directly.
2. **Name magic numbers**: `BULK_THRESHOLD = 100`, `BULK_DISCOUNT = 0.10`, `TAX_RATE = 0.20`.
3. **Extract small functions** that each do one thing: `discounted()`, `with_tax()`.
4. **Simplify**: drop `== True` and the empty `else`, and use a comprehension.

```python
# AFTER - reads like the specification
def final_prices(orders: list[dict], include_tax: bool = False) -> list[float]:
    """Return the final price of every PAID order, after discounts (and tax)."""
    prices = (discounted(order["amount"]) for order in orders if order["status"] == "paid")
    return [round(with_tax(p) if include_tax else p, 2) for p in prices]
```

`lesson.py` runs both versions on the same data and checks the results match.
In real projects, **write tests first** (Day 41). They're your safety net.

### 7. Pythonic idioms

| Instead of | Write |
|------------|-------|
| `for i in range(len(items)): items[i]` | `for item in items:` |
| index and value | `for i, item in enumerate(items):` |
| two lists in step | `for name, score in zip(names, scores):` |
| `if len(items) != 0:` | `if items:` |
| `if x == "a" or x == "b":` | `if x in {"a", "b"}:` |
| append in a loop | `[f(x) for x in items if cond(x)]` |
| `d[k] if k in d else 0` | `d.get(k, 0)` |
| a flag variable and a loop | `any(...)` / `all(...)` |
| `f = open(...)` ... `f.close()` | `with open(...) as f:` |

### 8. Clean functions

- Do **one** thing. If you need "and" to describe it, split it.
- Keep it short. It should fit on one screen.
- Use few parameters. Group related ones in a dataclass (Day 37).
- Avoid flag arguments. `save(user, True)` hides meaning, so use keywords or two functions.
- Return early with **guard clauses** instead of nesting `if` inside `if` inside `if`.
- Avoid surprises. Don't secretly modify arguments or globals.

---

## 🛠️ Let tools do the boring part

Install them once, inside your virtual environment (Day 40):

```bash
python -m pip install ruff black mypy
```

| Command | What it does |
|---------|-------------|
| `ruff check .` | Lints: unused imports, undefined names, style, bugs. Very fast. |
| `ruff check . --fix` | Fixes what it safely can |
| `ruff format .` | Formats code (black-compatible) |
| `black .` | The "uncompromising" formatter: no more style debates |
| `mypy .` | Type checking (Day 39) |

Configure them in `pyproject.toml`:

```toml
[tool.ruff]
line-length = 100
target-version = "py310"

[tool.ruff.lint]
# E/W = pycodestyle (PEP 8), F = pyflakes (bugs), I = import sorting,
# N = naming, D = docstrings, UP = modern syntax, B = common bugs, C90 = complexity
select = ["E", "W", "F", "I", "N", "UP", "B", "C90"]

[tool.ruff.lint.mccabe]
max-complexity = 10

[tool.black]
line-length = 100
```

Run them automatically before every commit with **pre-commit**
(`.pre-commit-config.yaml`), and in CI on every pull request. Then code reviews can
focus on logic, not on commas.

> 💡 In VS Code, install the **Ruff** extension and turn on *Format on Save*.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Comments that repeat the code (`x += 1  # add 1 to x`) | Noise that goes stale | Comment the *why*. Rename to explain the *what*. |
| Commented-out code left everywhere | Confusion about what's live | Delete it. Git remembers. |
| Clever one-liners | Nobody (including you, later) can read them | Prefer obvious over clever |
| Refactoring and changing behaviour at the same time | Bugs you can't trace | Refactor in small steps, with tests passing after each |
| Arguing about formatting in reviews | Wasted time | Let black/ruff decide |
| Mixing tabs and spaces | `TabError` | Configure your editor: spaces only |
| Giant functions with deep nesting | Hard to read, test and change | Guard clauses and extracted functions |

---

## 🧠 Pro Corner

**Cyclomatic complexity** counts independent paths through a function: 1 plus each
`if`/`elif`/`for`/`while`/`except`/`and`/`or`. Above about 10, a function is hard to test
completely. Measure it with `radon cc -s file.py`, or fail CI with ruff's `C901`.
Today's 🔴 exercise builds it with `ast`. Related metrics include **cognitive
complexity** (which penalises nesting) and **maintainability index**.

**Code smells to watch for** (Martin Fowler's *Refactoring*):

| Smell | Refactoring |
|-------|-------------|
| Long function | Extract Function |
| Long parameter list | Introduce Parameter Object (a dataclass) |
| Duplicated code | Extract and reuse (Don't Repeat Yourself, but don't abstract too early) |
| Deep nesting | Guard clauses / early return |
| Magic numbers | Named constants or enums |
| Feature envy (a method uses another object's data more than its own) | Move Method |
| Primitive obsession (`dict` everywhere) | Dataclasses, enums, value objects |

**Principles worth knowing:** **SOLID** (especially Single Responsibility and
Dependency Inversion), **KISS**, **YAGNI** ("you aren't gonna need it"), and the
**Boy Scout rule**: leave code a little cleaner than you found it.

**How linters work.** Text-based checks (line length, trailing whitespace) are the
easy part. Real linters tokenize or parse the code into an **AST**, then walk it with
visitors: `ast.NodeVisitor` subclasses with `visit_FunctionDef`, `visit_Compare`
and so on. That's why they aren't fooled by `== None` inside a string. Ruff is written in Rust
and runs hundreds of rules over a large codebase in milliseconds.

**Docstring styles:** Google (used here), NumPy (popular in science) and reST/Sphinx.
Tools like Sphinx and mkdocstrings turn docstrings into documentation websites.

**Modernising old code:** `ruff check --select UP --fix` (pyupgrade rules)
rewrites `Optional[int]` → `int | None`, `"%s" % x` → f-strings, and more, for your
target Python version.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each stub, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Is it `snake_case`? | 🟢 |
| 2 | Refactor: letter grades (guard clause, flat `if`) | 🟢 |
| 3 | Find long lines | 🟢 |
| 4 | Convert `camelCase` to `snake_case` | 🟡 |
| 5 | A mini style checker (E501, W191, W291, E711) | 🟡 |
| 6 | Refactor with Pythonic idioms | 🟡 |
| 7 | Find missing docstrings with `ast` | 🔴 |
| 8 | Cyclomatic complexity with `ast` | 🔴 |

Then run `ruff check` and `black --check` on an old exercise file of yours, and
fix what they report.

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is PEP 8, and is following it mandatory?</b></summary>

PEP 8 is Python's official style guide: layout, naming, whitespace, imports and
comparisons. Python doesn't enforce it, but it's the community standard, and most
teams enforce it automatically with a formatter and a linter. PEP 8 itself says to break a
rule when following it would hurt readability or consistency with surrounding code.
</details>

<details>
<summary><b>Q2. What does "refactoring" mean, and how do you do it safely?</b></summary>

Changing code's internal structure without changing its external behaviour.
Do it in small steps, with a good test suite that stays green after every step,
and commit often. Don't mix refactoring with new features or bug fixes in the same change.
</details>

<details>
<summary><b>Q3. Linter vs formatter?</b></summary>

A formatter (black, `ruff format`) rewrites code layout automatically and
deterministically, so style is never debated. A linter (ruff, flake8, pylint)
*analyses* code and reports problems formatting can't fix: unused variables,
undefined names, shadowed built-ins, overly complex functions and likely bugs.
</details>

<details>
<summary><b>Q4. What makes a good function?</b></summary>

It has one clear responsibility and a name that says what it does. It's short, takes few parameters,
has no hidden side effects, raises clear errors for bad input, and is easy to test in isolation. It also uses
guard clauses instead of deep nesting.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I know PEP 8's main layout and naming rules
- [ ] I can write a PEP 257 docstring with Args/Returns/Raises
- [ ] I can refactor in small steps and check that behaviour is unchanged
- [ ] I can replace `range(len(...))`, flag variables and nested ifs with Pythonic code
- [ ] I installed ruff (or black) and ran it on my own code
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [PEP 8 - Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [PEP 257 - Docstring Conventions](https://peps.python.org/pep-0257/)
- [PEP 20 - The Zen of Python](https://peps.python.org/pep-0020/)
- [Ruff documentation](https://docs.astral.sh/ruff/)
- [Black documentation](https://black.readthedocs.io/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
- [`ast`: Abstract Syntax Trees](https://docs.python.org/3/library/ast.html)

---

[⬅️ Day 42](../Day-42-Debugging-and-Logging/README.md) · [🏠 Course Home](../README.md) · [Day 44 ➡️](../Day-44-Concurrency-Threads-and-Processes/README.md)
