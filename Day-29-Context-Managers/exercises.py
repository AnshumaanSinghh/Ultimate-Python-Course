"""
Day 29 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Exercises 6 and 7 are small CLASSES. The method names are already written
for you - just fill in the bodies. (`self` is "this object". You can store
values on it, like self.start = 5, and read them in other methods.)

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import io
import time
from contextlib import ExitStack, contextmanager, redirect_stdout, suppress


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Read the first line safely
# -----------------------------------------------------------------------------
def read_first_line(path):
    """Open the UTF-8 text file at `path` with a `with` statement and return
    its first line WITHOUT the trailing newline ('' for an empty file).

    >>> read_first_line("poem.txt")      # file starts with "Roses are red\\n"
    'Roses are red'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - An HTML tag context manager
# -----------------------------------------------------------------------------
@contextmanager
def tag(name):
    """Print "<name>" when the with-block starts and "</name>" when it ends -
    EVEN IF the block raises an exception.

    with tag("b"):
        print("bold")
    # prints:  <b>  then  bold  then  </b>
    """
    yield  # TODO: add the printing (and a try/finally) around this yield


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Safe division with suppress
# -----------------------------------------------------------------------------
def safe_divide(a, b):
    """Return a / b, or None if b is zero. Use contextlib.suppress
    (no try/except allowed in this one!).

    >>> safe_divide(10, 4), safe_divide(1, 0)
    (2.5, None)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Capture printed output
# -----------------------------------------------------------------------------
def capture_output(func, *args):
    """Call func(*args) and return EVERYTHING it printed, as one string,
    without letting it reach the screen. Use contextlib.redirect_stdout.

    >>> capture_output(print, "hi", "there")
    'hi there\\n'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Temporarily change a dict value
# -----------------------------------------------------------------------------
@contextmanager
def temporary_value(settings, key, value):
    """Inside the with-block, settings[key] == value. Afterwards - even if the
    block raised - restore the old value, or DELETE the key if it wasn't
    there before.

    config = {"debug": False}
    with temporary_value(config, "debug", True):
        config["debug"]   ->  True
    config["debug"]       ->  False
    """
    yield  # TODO: replace with your implementation


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A Timer class
# -----------------------------------------------------------------------------
class Timer:
    """A context manager that measures how long its with-block takes.

    with Timer() as t:
        ...
    t.elapsed  ->  seconds as a float

    `clock` is the function used to read the time (tests pass a fake one).
    __enter__ must return the Timer itself so `as t` works.
    """

    def __init__(self, clock=time.perf_counter):
        self.clock = clock
        self.elapsed = None

    def __enter__(self):
        pass  # TODO: remember the start time, then return self

    def __exit__(self, exc_type, exc_value, traceback):
        pass  # TODO: set self.elapsed; return False so errors aren't hidden


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Your own Suppress class
# -----------------------------------------------------------------------------
class Suppress:
    """Like contextlib.suppress: silence the given exception types (and their
    subclasses) raised inside the with-block. Other exceptions propagate.
    Store the suppressed exception object in `self.exception` (None if
    nothing was suppressed).

    with Suppress(KeyError) as s:
        {}["missing"]
    s.exception  ->  KeyError('missing')
    """

    def __init__(self, *exception_types):
        self.exception_types = exception_types
        self.exception = None

    def __enter__(self):
        pass  # TODO

    def __exit__(self, exc_type, exc_value, traceback):
        pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Combine many managers with ExitStack
# -----------------------------------------------------------------------------
@contextmanager
def combined(*managers):
    """Enter every context manager in `managers` (left to right) and yield a
    LIST of their `as` values. When the block ends they must all exit in
    REVERSE order. If entering one of them fails, the ones already entered
    must still be exited. Use contextlib.ExitStack.

    with combined(open("a.txt"), open("b.txt")) as (a, b):
        ...
    """
    yield  # TODO: replace with your implementation


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
import os
import tempfile


def _check(label, test):
    """Run one test function and print PASS/FAIL without crashing."""
    try:
        test()
    except AssertionError as error:
        print(f"  [FAIL] {label} -> {error}")
        return False
    except Exception as error:  # a bug in the exercise code
        print(f"  [FAIL] {label} -> {type(error).__name__}: {error}")
        return False
    print(f"  [PASS] {label}")
    return True


def _test_ex1():
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "poem.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write("Roses are red\nViolets are blue\n")
        assert read_first_line(path) == "Roses are red", "expected 'Roses are red' (no newline)"
        empty = os.path.join(folder, "empty.txt")
        open(empty, "w", encoding="utf-8").close()
        assert read_first_line(empty) == "", "an empty file should give ''"


def _test_ex2():
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        with tag("b"):
            print("bold")
    assert buffer.getvalue() == "<b>\nbold\n</b>\n", f"printed {buffer.getvalue()!r}"
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        try:
            with tag("i"):
                raise ValueError("boom")
        except ValueError:
            pass
    assert buffer.getvalue() == "<i>\n</i>\n", "the closing tag must print even when the block raises"


def _test_ex3():
    assert safe_divide(10, 4) == 2.5, "10 / 4 is 2.5"
    assert safe_divide(1, 0) is None, "dividing by zero should give None"


def _test_ex4():
    assert capture_output(print, "hi", "there") == "hi there\n", "expected 'hi there\\n'"

    def chatty(n):
        for i in range(n):
            print("line", i)

    assert capture_output(chatty, 2) == "line 0\nline 1\n", "should capture every line printed"


def _test_ex5():
    config = {"debug": False}
    with temporary_value(config, "debug", True):
        assert config["debug"] is True, "inside the block the value should be True"
    assert config == {"debug": False}, f"old value must be restored, config is {config}"
    with temporary_value(config, "verbose", 2):
        assert config["verbose"] == 2, "a new key should be set inside the block"
    assert "verbose" not in config, "a key that didn't exist before must be deleted afterwards"
    try:
        with temporary_value(config, "debug", "temp"):
            raise RuntimeError("crash")
    except RuntimeError:
        pass
    assert config == {"debug": False}, "values must be restored even when the block raises"


def _test_ex6():
    times = iter([10.0, 12.5])
    with Timer(clock=lambda: next(times)) as t:
        pass
    assert isinstance(t, Timer), "__enter__ must return self"
    assert t.elapsed == 2.5, f"elapsed should be 12.5 - 10.0 = 2.5, got {t.elapsed}"
    times = iter([1.0, 4.0])
    timer = Timer(clock=lambda: next(times))
    try:
        with timer:
            raise ValueError("inside")
    except ValueError:
        pass
    else:
        raise AssertionError("Timer must NOT suppress exceptions")
    assert timer.elapsed == 3.0, "elapsed must be set even when the block raises"


def _test_ex7():
    with Suppress(KeyError) as s:
        {}["missing"]
    assert isinstance(s, Suppress), "__enter__ must return self"
    assert isinstance(s.exception, KeyError), "the suppressed exception should be stored"
    with Suppress(LookupError) as s:
        [][1]                              # IndexError is a subclass of LookupError
    assert isinstance(s.exception, IndexError), "subclasses should be suppressed too"
    with Suppress(KeyError) as s:
        pass
    assert s.exception is None, "nothing raised -> exception stays None"
    try:
        with Suppress(KeyError):
            int("x")
    except ValueError:
        pass
    else:
        raise AssertionError("other exception types must propagate")


def _test_ex8():
    events = []

    @contextmanager
    def resource(name, fail=False):
        if fail:
            raise OSError(f"cannot open {name}")
        events.append(f"enter {name}")
        try:
            yield name.upper()
        finally:
            events.append(f"exit {name}")

    with combined(resource("a"), resource("b"), resource("c")) as values:
        assert values == ["A", "B", "C"], f"should yield the list of values, got {values!r}"
        events.append("body")
    expected = ["enter a", "enter b", "enter c", "body", "exit c", "exit b", "exit a"]
    assert events == expected, f"events were {events}"

    events.clear()
    try:
        with combined(resource("a"), resource("b", fail=True)):
            events.append("body")
    except OSError:
        pass
    else:
        raise AssertionError("an error while entering should propagate")
    assert events == ["enter a", "exit a"], f"already-entered managers must be exited, events were {events}"


if __name__ == "__main__":
    print("Day 29 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Read the first line", _test_ex1),
        _check("Exercise 2 - HTML tag context manager", _test_ex2),
        _check("Exercise 3 - Safe division with suppress", _test_ex3),
        _check("Exercise 4 - Capture printed output", _test_ex4),
        _check("Exercise 5 - Temporarily change a value", _test_ex5),
        _check("Exercise 6 - Timer class", _test_ex6),
        _check("Exercise 7 - Your own Suppress", _test_ex7),
        _check("Exercise 8 - Combine with ExitStack", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
