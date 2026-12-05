# Day 42 - Debugging & Logging

> **Phase 5 - Professional Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 41 - Testing](../Day-41-Testing/README.md) · [🏠 Course Home](../README.md) · [Day 43 - Clean Code & PEP 8 ➡️](../Day-43-Clean-Code-and-PEP8/README.md)

---

## 🎯 What you'll learn today

- A repeatable **debugging process**, instead of random guessing
- How to read a **traceback** quickly
- Better print debugging with `f"{x=}"` and `!r`, and `assert` for sanity checks
- Using the built-in debugger: **`breakpoint()`** and **pdb**
- The **`logging`** module: levels, loggers, handlers, formatters and `dictConfig`
- Logging exceptions properly, and why lazy `%s` formatting matters

---

## 📖 Lesson

### 1. The debugging mindset

1. **Reproduce** the bug reliably, with the smallest input that fails.
2. **Read** the error message and traceback.
3. **Hypothesise**: "I think `total` is wrong because the loop skips an item".
4. **Test** the hypothesis by printing, logging, asserting or stepping through with the debugger.
5. **Fix** it, then add a test (Day 41) so it never comes back.

> 🦆 **Rubber-duck debugging:** explain the code line by line to someone, or to a rubber
> duck. You'll often spot the bug halfway through the explanation.

### 2. Reading a traceback

```
Traceback (most recent call last):
  File "shop.py", line 12, in <module>
    basket_total(["apple", "milk"])
  File "shop.py", line 9, in basket_total
    return sum(price_of(item) for item in items)
  File "shop.py", line 5, in price_of
    return prices[item]
KeyError: 'milk'
```

Read it **bottom-up**: the last line says **what** happened (`KeyError: 'milk'`).
The lines above show **where**, with the most recent call last. `price_of` failed, and
it was called by `basket_total`.

### 3. Print debugging, done well

```python
print(f"{items=} {total=}")      # items=['apple', 'bread'] total=2.75
print(f"{user_input!r}")         # '42 '  <- repr reveals the trailing space
```

### 4. `assert` for "this can't happen" checks

```python
assert 0 <= percent <= 100, f"percent out of range: {percent}"
```

Python's `-O` flag removes asserts. Never use them to validate user input.
Raise `ValueError` for that.

### 5. The debugger: `breakpoint()`

Put `breakpoint()` on any line, run the program, and it **pauses** there with a
`(Pdb)` prompt:

```python
def compound_interest(principal, rate, years):
    balance = principal
    for year in range(1, years + 1):
        breakpoint()                  # pauses here every time round the loop
        balance = balance * (1 + rate)
    return balance
```

| Command | Does |
|---------|------|
| `p expr` / `pp expr` | Print / pretty-print a value |
| `n` | **N**ext line (step over calls) |
| `s` | **S**tep into a function call |
| `c` | **C**ontinue to the next breakpoint |
| `l` / `ll` | List code around here / the whole function |
| `w` | **W**here am I? (the call stack) |
| `u` / `d` | Move up / down the stack |
| `b 42` | Set a breakpoint at line 42 |
| `q` | Quit |

In **VS Code**, click left of a line number to set a red-dot breakpoint, then press
**F5**. You get the same debugger with buttons, a variables panel and a call stack.

### 6. Logging: `print()` with superpowers

```python
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger(__name__)

log.debug("hidden: below the INFO threshold")
log.info("Shop opened")
log.warning("Only %d loaves left", 2)
log.error("Payment service did not respond")
```

| Level | Use for |
|-------|---------|
| `DEBUG` | Detailed diagnostic information |
| `INFO` | Normal events ("order received") |
| `WARNING` | Something unexpected, still working (**the default threshold**) |
| `ERROR` | An operation failed |
| `CRITICAL` | The program may not be able to continue |

Why not `print()`? With logging, you can switch levels on and off without editing code, send
output to files or servers, and every line can carry a time, level and source.

### 7. Loggers, handlers, formatters

| Piece | Role | Example |
|-------|------|---------|
| **Logger** | What your code calls. Named and hierarchical (`app.orders` is a child of `app`). | `logging.getLogger(__name__)` |
| **Handler** | Where messages go | `StreamHandler`, `FileHandler`, `RotatingFileHandler` |
| **Formatter** | What each line looks like | `"%(asctime)s %(levelname)s %(message)s"` |

Each handler can have its own level, for example everything on the console and only
warnings in a file. Messages **propagate** from child loggers up to their parents.

### 8. Lazy formatting

```python
log.debug(f"report: {report}")    # builds the string even when DEBUG is off
log.debug("report: %s", report)   # only builds it if the message will be shown
```

### 9. Logging exceptions

```python
try:
    charge(card)
except PaymentError:
    log.exception("Charging card failed")   # ERROR level plus the full traceback
```

### 10. `dictConfig`

Applications configure logging **once**, at start-up:

```python
logging.config.dictConfig({
    "version": 1,
    "formatters": {"short": {"format": "[%(levelname)s] %(name)s - %(message)s"}},
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "short"}},
    "root": {"level": "INFO", "handlers": ["console"]},
})
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting a `breakpoint()` in committed code | The program freezes in production | Search before committing, or set `PYTHONBREAKPOINT=0` |
| `log.debug(...)` shows nothing | The default level is `WARNING` | `basicConfig(level=logging.DEBUG)` or `logger.setLevel(...)` |
| Adding a handler every time a function runs | Each message prints 2, 3, 4... times | Configure once, and check `if not logger.handlers` |
| `except Exception: pass` | Errors vanish silently | Catch specific errors and `log.exception(...)` |
| `basicConfig()` called after logging started | It silently does nothing | Call it first, or pass `force=True` |
| Logging passwords, tokens, card numbers | Secrets in log files | Never log secrets. Mask them. |
| `log.info("x=" + str(x))` | Wasted work and messages that can't be grouped | `log.info("x=%s", x)` |

---

## 🧠 Pro Corner

**Libraries vs applications.** A library should only do
`logger = logging.getLogger(__name__)`. It should never call `basicConfig` or add handlers. Python adds a
"last resort" handler that prints WARNING+ to stderr if nobody configured anything.
The **application** decides where logs go.

**The logging flow.** `logger.info()` → is INFO enabled for this logger (its
*effective* level, inherited from parents)? → create a `LogRecord` → logger **filters** →
each handler checks its own level and filters → its formatter renders the record →
then the record **propagates** to the parent logger's handlers. Understanding this
explains every "why is my message printed twice / not at all?" puzzle.

**Structured logging.** Emit one JSON object per line (`{"level": "...",
"order_id": 17, ...}`) so tools like Loki, Elasticsearch and Datadog can filter by field. Add
context with `extra={...}`, a `LoggerAdapter`, or a `logging.Filter` that injects a
request ID into every record. Libraries: **structlog**, python-json-logger.

**Performance.** Disabled levels are cheap, *if* you use lazy arguments. Guard
truly expensive work with `if logger.isEnabledFor(logging.DEBUG):`. For high-volume
or slow handlers (network), use `QueueHandler` + `QueueListener` so logging never
blocks the request thread.

**Production handlers:** `RotatingFileHandler` (by size), `TimedRotatingFileHandler`
(daily files), `SysLogHandler`, `SMTPHandler` (email on CRITICAL). In containers,
just log to stdout/stderr and let the platform collect it (12-factor apps).

**Debugging power tools:**

| Tool | Use |
|------|-----|
| `python -m pdb script.py` | Run under the debugger. It stops at an uncaught exception (post-mortem). |
| `import pdb; pdb.pm()` | Post-mortem of the last exception, in the REPL |
| `python -X dev script.py` | Dev mode: extra warnings, resource leak and asyncio debug checks |
| `faulthandler.enable()` | Dump tracebacks on segfaults or hangs (`faulthandler.dump_traceback_later`) |
| `sys.excepthook` | Customise how uncaught exceptions are reported |
| `warnings` module | Deprecations. `python -W error` turns them into exceptions. |
| `traceback.print_exc()` / `format_exc()` | Print or capture the current traceback |
| `git bisect` | Binary-search your history for the commit that introduced a bug |

**Remote and IDE debugging:** `debugpy` (VS Code's engine) can attach to a running
process or a container. pdb++ and ipdb improve the terminal debugger.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py) and run:

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Debug: the average is wrong | 🟢 |
| 2 | Debug: the maximum is wrong for negatives | 🟢 |
| 3 | Parse a log line | 🟢 |
| 4 | Count log levels | 🟡 |
| 5 | Build a configured logger (no duplicate handlers!) | 🟡 |
| 6 | Log an exception properly | 🟡 |
| 7 | A JSON formatter | 🔴 |
| 8 | A logging decorator | 🔴 |

For Exercises 1 and 2, try `breakpoint()` instead of `print()`. It's worth
getting comfortable with the debugger.

Stuck? Peek at [`solutions.py`](solutions.py). Every answer is explained.

---

## 💼 Interview questions

<details>
<summary><b>Q1. Why use logging instead of print?</b></summary>

Logging has severity levels you can filter at runtime without changing code,
multiple destinations (console, files, remote services) via handlers, consistent
formatting with timestamps and source information, per-module control through the logger
hierarchy, and lazy formatting. `print` has none of that and always goes to stdout.
</details>

<details>
<summary><b>Q2. Why is my log message printed twice?</b></summary>

Usually the message is handled by a handler on its own logger *and* propagates to
a parent (often root) logger that also has a handler. Or a handler was added more
than once. Fix it by configuring handlers in one place, or setting `propagate = False` on the
child logger.
</details>

<details>
<summary><b>Q3. What's the difference between <code>logger.error()</code> and <code>logger.exception()</code>?</b></summary>

Both log at ERROR level. `exception()` also attaches the current exception's
traceback (`exc_info=True`), so it should be called from inside an `except`
block. You can get the same with `logger.error(..., exc_info=True)`, or at another level
with `logger.warning(..., exc_info=True)`.
</details>

<details>
<summary><b>Q4. Why <code>log.info("user %s", name)</code> rather than an f-string?</b></summary>

The %-arguments are only interpolated if the record is actually emitted, which saves
work for disabled levels. The unformatted template (`"user %s"`) is also kept on
the record, so log aggregators can group identical messages, and an exception in
`__str__` won't crash the caller.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can read a traceback bottom-up and find the failing line
- [ ] I used `breakpoint()` and the commands `n`, `s`, `p` and `c`
- [ ] I can set up logging with a level and format
- [ ] I know the roles of loggers, handlers and formatters
- [ ] I use `log.exception()` in `except` blocks and lazy `%s` arguments
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [Logging Cookbook](https://docs.python.org/3/howto/logging-cookbook.html)
- [`pdb`: The Python Debugger](https://docs.python.org/3/library/pdb.html)
- [`traceback`](https://docs.python.org/3/library/traceback.html)
- [Debugging in VS Code](https://code.visualstudio.com/docs/python/debugging)
- [PEP 553 - Built-in `breakpoint()`](https://peps.python.org/pep-0553/)

---

[⬅️ Day 41](../Day-41-Testing/README.md) · [🏠 Course Home](../README.md) · [Day 43 ➡️](../Day-43-Clean-Code-and-PEP8/README.md)
