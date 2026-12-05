# Day 22 - Exceptions

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 21 - File Handling](../Day-21-File-Handling/README.md) · [🏠 Course Home](../README.md) · [Day 23 - CSV & JSON ➡️](../Day-23-CSV-and-JSON/README.md)

---

## 🎯 What you'll learn today

- What **exceptions** are and how to read them
- How to handle errors with `try` / `except` / `else` / `finally`
- How to **raise** exceptions from your own functions
- How the built-in **exception hierarchy** works, and why it matters for `except`
- How to design **custom exceptions**
- How to keep the original error with **exception chaining** (`raise ... from ...`)
- The difference between **EAFP** and **LBYL**, and which one Python prefers

---

## 📖 Lesson

### 1. What is an exception?

When something goes wrong at runtime, Python **raises an exception**: an object that
describes the problem. If nothing handles it, the program stops and prints a traceback.

| Code | Exception | Meaning |
|------|-----------|---------|
| `int("abc")` | `ValueError` | Right type, wrong value |
| `"age" + 5` | `TypeError` | Wrong type for the operation |
| `[1, 2][10]` | `IndexError` | No such position |
| `{"a": 1}["b"]` | `KeyError` | No such key |
| `10 / 0` | `ZeroDivisionError` | Division by zero |
| `open("missing.txt")` | `FileNotFoundError` | No such file |

### 2. `try` / `except`

Put risky code in `try`. If it raises, Python jumps to a matching `except` block
instead of crashing:

```python
try:
    age = int(input("Your age: "))
except ValueError:
    print("Please type a whole number.")
```

You can have several `except` blocks (the first match wins), catch several types with a
tuple, and get the exception object with `as`:

```python
try:
    result = a / b
except ZeroDivisionError:
    print("can't divide by zero")
except (TypeError, ValueError) as error:
    print("bad input:", error)
```

> ⚠️ Never write a bare `except:`. It also catches `KeyboardInterrupt` (Ctrl+C) and
> `SystemExit`, and hides real bugs. Name the exceptions you expect.

### 3. `else` and `finally`

```python
try:
    score = int(text)          # only the line that can fail
except ValueError:
    print("not a number")      # runs if try raised
else:
    print("got", score)        # runs if try did NOT raise
finally:
    print("done")              # ALWAYS runs - even after return or a crash
```

Keep the `try` block small. Success code goes in `else`, so you don't accidentally
catch errors it raises. Use `finally` for clean-up, although a `with` block is usually better.

### 4. Raising exceptions

Your functions should **raise** when they get bad input, rather than printing a message
or returning a strange value like `-1`:

```python
def set_age(age):
    if age < 0:
        raise ValueError(f"age can't be negative, got {age}")
    return age
```

Inside an `except` block, a bare `raise` re-raises the same exception. That's useful
for logging an error and letting it continue upwards.

### 5. The exception hierarchy

Exceptions form a family tree. Catching a parent class also catches every child:

```
BaseException
 ├── SystemExit, KeyboardInterrupt    <- leave these alone
 └── Exception                        <- all "ordinary" errors
      ├── ArithmeticError
      │    └── ZeroDivisionError
      ├── LookupError
      │    ├── IndexError
      │    └── KeyError
      ├── OSError
      │    ├── FileNotFoundError
      │    └── PermissionError
      ├── ValueError
      └── TypeError
```

`except LookupError:` handles both `KeyError` and `IndexError`. Put **specific**
`except` blocks before general ones.

### 6. Custom exceptions

Create your own exception types by subclassing `Exception`. (Classes are covered on
Day 31. For now, read the line as "a new kind of Exception".) Give your project
**one base class**, so callers can catch "anything from this library", with specific
subclasses beneath it:

```python
class BankError(Exception):
    """Base class for all banking errors."""

class AccountNotFoundError(BankError):
    pass

class InsufficientFundsError(BankError):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"tried to withdraw {amount}, balance is {balance}")

try:
    withdraw("ACC-1", 500)
except InsufficientFundsError as error:
    print("short by", error.amount - error.balance)
except BankError as error:
    print("other bank problem:", error)
```

### 7. Exception chaining

When you catch a low-level error and raise a more meaningful one, use `from` to keep
the original as the **cause**:

```python
def read_port(config):
    try:
        return int(config["port"])
    except KeyError as error:
        raise ConfigError("config has no 'port' setting") from error
```

The traceback shows both errors ("The above exception was the direct cause of the
following exception"), and `error.__cause__` holds the original. Use `from None` to
deliberately hide an irrelevant internal cause.

### 8. EAFP vs LBYL

```python
# LBYL - Look Before You Leap
if key in stock:
    value = stock[key]

# EAFP - Easier to Ask Forgiveness than Permission (more Pythonic)
try:
    value = stock[key]
except KeyError:
    value = 0
```

EAFP avoids **race conditions** (a file can vanish between `exists()` and `open()`),
keeps the success path fast, and works naturally with duck typing. LBYL is fine when
the check is cheap and failure is common. For dicts, `stock.get(key, 0)` beats both.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Bare `except:` or `except Exception: pass` | Real bugs (typos, `NameError`s) vanish silently | Catch the specific exceptions you expect, and at least log the rest. |
| A huge `try` block | You catch errors from lines you didn't mean to protect | Wrap only the line that can fail; put the rest in `else`. |
| `except Exception:` before `except ValueError:` | The specific handler never runs | Order handlers from most specific to most general. |
| `raise ValueError` with no message | Users can't tell what went wrong | Include the bad value: `raise ValueError(f"bad age: {age!r}")`. |
| Returning `-1` or `None` to signal errors | Callers forget to check and the error spreads | Raise an exception instead. |
| `raise NewError(...)` inside `except` without `from` | A confusing "During handling..." traceback | `raise NewError(...) from error` (or `from None`). |
| `except (ValueError or TypeError):` | Only catches `ValueError` (`or` returns the first truthy value) | Use a tuple: `except (ValueError, TypeError):`. |

---

## 🧠 Pro Corner

**Zero-cost exceptions (3.11+).** CPython 3.11 replaced the old `SETUP_FINALLY` block
stack with an **exception table** built at compile time. Entering a `try` costs
nothing at runtime. Only actually *raising* is expensive: the exception object and
traceback are created and the table is searched while frames unwind. So try/except
in hot loops is fine when exceptions are rare. Don't use exceptions for ordinary
control flow inside tight loops.

**`__cause__`, `__context__` and `__suppress_context__`.** `raise X from Y` sets
`X.__cause__ = Y` and `X.__suppress_context__ = True`. Any exception raised inside an
`except` block also gets the in-flight exception as `__context__` (implicit
chaining). `from None` suppresses the context in the traceback.

**Notes (3.11+).** `error.add_note("while parsing row 7")` attaches extra context without
changing the type or message, and it's shown at the end of the traceback. Libraries use
it to add context as an exception passes through layers.

**Exception groups and `except*` (3.11+, PEP 654).** Concurrent code (e.g.
`asyncio.TaskGroup`, Day 45) can fail in several ways at once. An `ExceptionGroup`
bundles them, and `except*` handles each type separately:

```python
try:
    raise ExceptionGroup("validation", [ValueError("email"), TypeError("age")])
except* ValueError as group:
    print("value errors:", group.exceptions)
except* TypeError as group:
    print("type errors:", group.exceptions)
```

(`except*` is a *syntax* error on 3.10, so the lesson demonstrates
`ExceptionGroup.split()` behind a version check instead.)

**Designing exception APIs.** Give a library one base exception, raise specific
subclasses, and consider multiple inheritance to fit standard categories, for example
`class InvalidAmount(BankError, ValueError)`, so callers can catch either.
Store data as attributes rather than only formatting it into the message. Document
which exceptions each public function raises.

**Clean-up order.** `finally` runs even if `try` executes `return`, `break` or
`continue`. A `return` *inside* `finally` silently swallows any in-flight exception,
so never do it (3.14 emits a `SyntaxWarning` for it, per PEP 765). For resources,
prefer context managers (`with`), covered in depth on Day 29.

**`assert` is not error handling.** Assertions are removed when Python runs with `-O`,
so never use them to validate user input. Use them for internal invariants and in tests.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Safe integer conversion | 🟢 |
| 2 | Safe division | 🟢 |
| 3 | Validate an age (raise) | 🟢 |
| 4 | Get an item with a default (EAFP) | 🟢 |
| 5 | Parse a list of scores, collecting errors | 🟡 |
| 6 | A custom exception hierarchy | 🟡 |
| 7 | Exception chaining in a config loader | 🔴 |
| 8 | A retry helper | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between <code>else</code> and <code>finally</code> in a try statement?</b></summary>

`else` runs only when the `try` block finished **without** raising. `finally` runs
**always**: after success, after a handled or unhandled exception, and even after
`return`, `break` or `continue` inside the `try`.
</details>

<details>
<summary><b>Q2. Why is a bare <code>except:</code> considered bad practice?</b></summary>

It catches `BaseException`, including `KeyboardInterrupt` and `SystemExit`, so the
program can't be stopped cleanly. It also hides programming errors such as `NameError`
and `AttributeError`. Catch specific exceptions, or `Exception` at a top-level boundary
where you log the error.
</details>

<details>
<summary><b>Q3. What does <code>raise ... from ...</code> do?</b></summary>

It raises a new exception and sets its `__cause__` to the original one, so tracebacks
show both ("direct cause"). It's used to translate low-level errors into
domain-specific ones without losing debugging information. `from None` suppresses the
chained context.
</details>

<details>
<summary><b>Q4. Explain EAFP vs LBYL. Which does Python prefer?</b></summary>

LBYL checks preconditions before acting (`if key in d:`). EAFP attempts the operation
and handles the exception (`try: d[key] except KeyError:`). Python culture prefers EAFP:
it avoids race conditions between check and use, keeps the happy path fast, and suits
duck typing.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can write `try` / `except` / `else` / `finally` and explain when each part runs
- [ ] I raise exceptions with helpful messages in my own functions
- [ ] I can explain the exception hierarchy and order my `except` blocks correctly
- [ ] I can create a custom exception hierarchy and use `raise ... from ...`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and tried `add_note()` on Python 3.11+

---

## 📚 Further reading

- [Python tutorial - Errors and exceptions](https://docs.python.org/3/tutorial/errors.html)
- [Built-in exceptions and the hierarchy](https://docs.python.org/3/library/exceptions.html#exception-hierarchy)
- [The `try` statement](https://docs.python.org/3/reference/compound_stmts.html#the-try-statement)
- [`traceback` module](https://docs.python.org/3/library/traceback.html)
- [PEP 3134 - Exception chaining](https://peps.python.org/pep-3134/)
- [PEP 654 - Exception groups and `except*`](https://peps.python.org/pep-0654/)
- [PEP 678 - Enriching exceptions with notes](https://peps.python.org/pep-0678/)

---

[⬅️ Day 21](../Day-21-File-Handling/README.md) · [🏠 Course Home](../README.md) · [Day 23 ➡️](../Day-23-CSV-and-JSON/README.md)
