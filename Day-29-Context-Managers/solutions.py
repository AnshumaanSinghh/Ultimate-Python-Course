"""
Day 29 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import io
import time
from contextlib import ExitStack, contextmanager, redirect_stdout, suppress


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Read the first line safely
# -----------------------------------------------------------------------------
def read_first_line(path):
    """Return the first line of a UTF-8 file without its newline."""
    # `with` closes the file as soon as the block ends - even though we
    # `return` from inside it.
    with open(path, encoding="utf-8") as file:
        return file.readline().rstrip("\n")   # readline() gives '' at end of file

# NOTE: rstrip("\n") removes only the newline. Plain rstrip() would also
#       remove meaningful trailing spaces.
# PRO TIP: on Windows-style files Python's universal newline mode already
#          turned "\r\n" into "\n" for us, so this works everywhere.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - An HTML tag context manager
# -----------------------------------------------------------------------------
@contextmanager
def tag(name):
    """Print <name> before the block and </name> after it, always."""
    print(f"<{name}>")
    try:
        yield                    # the with-block runs here
    finally:
        print(f"</{name}>")      # finally = runs even if the block raised

# GOTCHA: without try/finally, an exception in the block is thrown INTO the
#         generator at the yield, and the closing print would be skipped.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Safe division with suppress
# -----------------------------------------------------------------------------
def safe_divide(a, b):
    """Return a / b, or None if b is zero."""
    result = None                       # the fallback if division fails
    with suppress(ZeroDivisionError):   # swallow ONLY this error type
        result = a / b                  # if this raises, the assignment never happens
    return result

# PRO VERSION: for something this small, an explicit check reads better:
#     return None if b == 0 else a / b
# suppress shines when "ignore this specific failure" IS the intent, e.g.
#     with suppress(FileNotFoundError): os.remove(path)


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Capture printed output
# -----------------------------------------------------------------------------
def capture_output(func, *args):
    """Call func(*args) and return everything it printed."""
    buffer = io.StringIO()             # an in-memory "file" to write into
    with redirect_stdout(buffer):      # print() now writes to buffer...
        func(*args)
    return buffer.getvalue()           # ...and sys.stdout is restored afterwards

# GOTCHA: redirect_stdout swaps the global sys.stdout, so it isn't safe when
#         several threads print at the same time.
# PRO TIP: tests often use this exact pattern to assert on printed output.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Temporarily change a dict value
# -----------------------------------------------------------------------------
_MISSING = object()   # a unique "sentinel" - can't be confused with any real value


@contextmanager
def temporary_value(settings, key, value):
    """Set settings[key] = value inside the block; restore afterwards."""
    old = settings.get(key, _MISSING)   # remember what was there (or that nothing was)
    settings[key] = value
    try:
        yield settings
    finally:                            # restore no matter how the block ends
        if old is _MISSING:
            del settings[key]           # the key didn't exist before -> remove it
        else:
            settings[key] = old

# NOTE: why not use None as "missing"? Because None might be a REAL stored
#       value. A private object() sentinel avoids that ambiguity.
# PRO TIP: unittest.mock.patch.dict(settings, {key: value}) does the same in tests.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A Timer class
# -----------------------------------------------------------------------------
class Timer:
    """Measure how long the with-block takes."""

    def __init__(self, clock=time.perf_counter):
        self.clock = clock
        self.elapsed = None

    def __enter__(self):
        self.start = self.clock()      # remember when the block began
        return self                    # so `with Timer() as t` gives us the Timer

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = self.clock() - self.start   # runs even if the block raised
        return False                   # never hide the caller's exceptions

# PRO TIP: injecting `clock` makes the class testable with a fake clock - no
#          sleeping, no flaky timing assertions.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Your own Suppress class
# -----------------------------------------------------------------------------
class Suppress:
    """Silence the given exception types raised in the with-block."""

    def __init__(self, *exception_types):
        self.exception_types = exception_types
        self.exception = None

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # No exception: nothing to do. Returning False (or None) is fine.
        if exc_type is None:
            return False
        # issubclass with a TUPLE checks all types at once and includes subclasses.
        if issubclass(exc_type, self.exception_types):
            self.exception = exc_value
            return True        # True tells Python: "handled - don't re-raise"
        return False           # anything else propagates normally

# NOTE: the real contextlib.suppress is about 15 lines of almost exactly this.
# GOTCHA: suppress(Exception) would hide bugs like NameError and TypeError.
#         Always list the narrowest exception types you expect.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Combine many managers with ExitStack
# -----------------------------------------------------------------------------
@contextmanager
def combined(*managers):
    """Enter all managers, yield their values, exit them in reverse order."""
    with ExitStack() as stack:
        # enter_context() calls __enter__ and REGISTERS __exit__ on the stack.
        # If entering manager #2 fails, ExitStack still exits manager #1.
        values = [stack.enter_context(manager) for manager in managers]
        yield values
    # Leaving the ExitStack exits everything it entered, last-in-first-out.

# PRO TIP: exceptions raised in the with-block are thrown in at the `yield`,
#          propagate through the ExitStack (which passes them to each __exit__),
#          and then out to the caller - so error handling composes correctly.
# PRO VERSION: contextlib.ExitStack can be used directly at the call site:
#     with ExitStack() as stack:
#         files = [stack.enter_context(open(p, encoding="utf-8")) for p in paths]


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 29 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
