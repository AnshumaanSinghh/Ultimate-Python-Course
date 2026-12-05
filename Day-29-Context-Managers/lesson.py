"""
Day 29 - Context Managers
=========================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

NOTE: Files created in this lesson live in a temporary folder that is
deleted automatically, so your project folder stays clean.
"""

import io
import os
import sys
import tempfile
import time
from contextlib import ExitStack, contextmanager, nullcontext, redirect_stdout, suppress
from pathlib import Path


# =============================================================================
# 1. THE PROBLEM: CLEANING UP
# =============================================================================
print("=" * 60)
print("1. The problem: cleaning up")
print("=" * 60)

# A temporary folder for this lesson - and, as you'll see, TemporaryDirectory
# is itself a context manager!
with tempfile.TemporaryDirectory() as temp_name:
    work_dir = Path(temp_name)
    notes = work_dir / "notes.txt"

    # The risky way: if write() raised an error, close() would never run.
    file = open(notes, "w", encoding="utf-8")
    file.write("hello\n")
    file.close()

    # The safe-but-wordy way: try/finally guarantees close() runs.
    file = open(notes, "a", encoding="utf-8")
    try:
        file.write("world\n")
    finally:
        file.close()                          # ALWAYS runs, error or not
    print("closed after try/finally?", file.closed)   # True

    # ==========================================================================
    # 2. with: CLEANUP BUILT IN
    # ==========================================================================
    print()
    print("=" * 60)
    print("2. The with statement")
    print("=" * 60)

    with open(notes, encoding="utf-8") as file:   # __enter__ returns the file -> `file`
        print("inside with, closed?", file.closed)  # False
        print("contents:", file.read().split())
    print("after with, closed? ", file.closed)      # True - closed automatically

    # Even an exception can't skip the cleanup:
    try:
        with open(notes, encoding="utf-8") as file:
            raise ValueError("something went wrong mid-way")
    except ValueError as error:
        print("caught:", error, "| file closed anyway?", file.closed)   # True

# Leaving the outer `with` deleted the whole temporary folder.
print("temp folder still exists?", os.path.exists(temp_name))   # False


# =============================================================================
# 3. THE EASY WAY: @contextmanager
# =============================================================================
print()
print("=" * 60)
print("3. @contextmanager")
print("=" * 60)


@contextmanager
def tag(name):
    """Print an opening and closing HTML tag around the with-block."""
    print(f"<{name}>")        # SETUP - runs when the with-block starts
    try:
        yield                 # the with-block's body runs HERE
    finally:
        print(f"</{name}>")   # CLEANUP - runs when the block ends, even on error


with tag("p"):
    print("Hello, context managers!")

# Nesting works naturally:
with tag("ul"):
    with tag("li"):
        print("item")


# The yielded value becomes the `as` variable.
@contextmanager
def timed(label):
    start = time.perf_counter()
    try:
        yield start                      # give the start time to the caller
    finally:
        print(f"[{label}] took {time.perf_counter() - start:.4f}s")


with timed("sum") as started_at:
    total = sum(range(500_000))
print("started_at is a number:", isinstance(started_at, float))


# GOTCHA: without try/finally, an exception skips your cleanup code.
@contextmanager
def fragile():
    print("  fragile: setup")
    yield
    print("  fragile: cleanup")          # skipped if the body raises!


try:
    with fragile():
        raise KeyError("oops")
except KeyError:
    print("  -> notice: 'fragile: cleanup' never printed")


# =============================================================================
# 4. THE CLASS WAY: __enter__ AND __exit__
# =============================================================================
print()
print("=" * 60)
print("4. Class-based context managers")
print("=" * 60)

# (Classes are covered on Day 31. For now: `self` means "this object", and
#  __init__ runs when the object is created.)


class Timer:
    """Measure how long the with-block takes."""

    def __init__(self, label="block"):
        self.label = label
        self.elapsed = None

    def __enter__(self):
        self.start = time.perf_counter()
        return self                      # this object becomes the `as` variable

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        print(f"  Timer({self.label!r}) exiting, exception: {exc_type}")
        return False                     # False = don't hide any exception


with Timer("squares") as t:
    squares = [n * n for n in range(200_000)]
print(f"elapsed is now available: {t.elapsed:.4f}s")


# =============================================================================
# 5. HANDLING EXCEPTIONS IN __exit__
# =============================================================================
print()
print("=" * 60)
print("5. Exceptions and __exit__")
print("=" * 60)


class IgnoreErrors:
    """Suppress the given exception types (a mini contextlib.suppress)."""

    def __init__(self, *exception_types):
        self.exception_types = exception_types

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            print("  no exception happened")
            return False
        print(f"  __exit__ received: {exc_type.__name__}: {exc_value}")
        # Returning True SUPPRESSES the exception. issubclass also matches subclasses.
        return issubclass(exc_type, self.exception_types)


with IgnoreErrors(ZeroDivisionError):
    print("  1 / 0 =", 1 / 0)            # raises... but gets suppressed
print("still running after the suppressed error!")

with IgnoreErrors(ZeroDivisionError):
    print("  this block is fine")

try:
    with IgnoreErrors(ZeroDivisionError):
        int("not a number")              # ValueError is NOT in our list...
except ValueError:
    print("...so the ValueError propagated, as it should")


# A @contextmanager can handle errors too, with try/except around the yield.
@contextmanager
def transaction(log):
    log.append("BEGIN")
    try:
        yield
    except Exception:
        log.append("ROLLBACK")           # undo on error...
        raise                            # ...and re-raise so the caller knows
    else:
        log.append("COMMIT")             # only if the body succeeded


log = []
with transaction(log):
    pass
try:
    with transaction(log):
        raise RuntimeError("bad data")
except RuntimeError:
    pass
print("transaction log:", log)           # ['BEGIN', 'COMMIT', 'BEGIN', 'ROLLBACK']


# =============================================================================
# 6. contextlib GOODIES
# =============================================================================
print()
print("=" * 60)
print("6. contextlib tools")
print("=" * 60)

# suppress: ignore one specific kind of error, in one small place.
with suppress(FileNotFoundError):
    os.remove("this_file_does_not_exist.tmp")
print("suppress: deleting a missing file didn't crash")

# redirect_stdout: capture what print() writes.
buffer = io.StringIO()
with redirect_stdout(buffer):
    print("this goes into the buffer, not the screen")
print("captured text:", repr(buffer.getvalue()))

# nullcontext: a "do nothing" manager - perfect when a manager is optional.
def process(lock=None):
    with lock if lock is not None else nullcontext():
        return "processed"


print("nullcontext:", process())

# ExitStack: manage a VARIABLE number of context managers.
with ExitStack() as stack:
    for name in ["a", "b", "c"]:
        stack.enter_context(tag(name))   # each tag opens now...
    print("  (all three are open)")
# ...and they close in REVERSE order when the stack exits: </c> </b> </a>


# =============================================================================
# 7. SEVERAL MANAGERS IN ONE with
# =============================================================================
print()
print("=" * 60)
print("7. Several managers in one with")
print("=" * 60)

with tag("outer"), tag("inner"):         # entered left -> right, exited right -> left
    print("  body")

# Python 3.10+: brackets allow one manager per line.
with (
    tag("first"),
    tag("second"),
):
    print("  body with parenthesised managers")


# =============================================================================
# 8. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

# PRO TIP: @contextmanager objects can also be used as DECORATORS
#          (they inherit from contextlib.ContextDecorator).
@tag("section")
def render():
    print("  rendered content")


render()

# PRO TIP: ExitStack.callback registers any cleanup function, and pop_all()
#          transfers ownership - "open everything or nothing" in a few lines.
cleanup_order = []
with ExitStack() as stack:
    stack.callback(cleanup_order.append, "first registered")
    stack.callback(cleanup_order.append, "second registered")
print("callbacks run LIFO:", cleanup_order)

# PRO TIP: methods are looked up on the TYPE, not the instance (PEP 343).
class Weird:
    pass


w = Weird()
w.__enter__ = lambda: "instance attribute"   # ignored by `with`!
try:
    with w:
        pass
except (AttributeError, TypeError) as error:    # TypeError on 3.11+, AttributeError on 3.10
    print("with ignores instance attributes:", type(error).__name__)

# PRO TIP: decimal.localcontext temporarily changes calculation settings.
from decimal import Decimal, localcontext

with localcontext() as ctx:
    ctx.prec = 5
    print("Decimal(1)/7 with 5 digits:", Decimal(1) / 7)
print("Decimal(1)/7 default:       ", Decimal(1) / 7)

# PRO TIP: contextlib.chdir (3.11+) temporarily changes the working directory.
if sys.version_info >= (3, 11):
    from contextlib import chdir

    before = os.getcwd()
    with chdir(tempfile.gettempdir()):
        inside = os.getcwd()
    print("chdir restored the working directory:", os.getcwd() == before and inside != before)


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- with guarantees cleanup: __enter__ at the start, __exit__ at the end")
print("- @contextmanager: setup, yield (in try), cleanup (in finally)")
print("- Classes: __enter__ returns the 'as' value; __exit__ gets error details")
print("- __exit__ returning True suppresses the exception - use with care")
print("- contextlib: suppress, redirect_stdout, nullcontext, ExitStack")
print("\nNext up: Day 30 - Project: Expense Tracker.")
