"""
Day 42 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import functools
import json
import logging
import sys


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Debug: the average is wrong
# -----------------------------------------------------------------------------
# THE BUG: range(1, len(numbers)) starts at index 1, so the FIRST number was
# never added. print(f"{i=} {total=}") in the loop shows i starting at 1.
# THE FIX: loop over the items directly - no indexes, no off-by-one errors.
def average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(numbers)

# PRO VERSION:  return sum(numbers) / len(numbers)
# or statistics.fmean(numbers), which is fast and accurate for floats.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Debug: the maximum is wrong for negative numbers
# -----------------------------------------------------------------------------
# THE BUG: starting at 0 assumes at least one number is positive. With
# [-5, -2, -9], nothing beats 0, so 0 was returned - a value not even in the list!
# THE FIX: start with the first real value.
def find_max(numbers):
    biggest = numbers[0]
    for number in numbers[1:]:
        if number > biggest:
            biggest = number
    return biggest

# NOTE: numbers[0] raises IndexError for an empty list - arguably correct, since
# an empty list has no maximum (the built-in max([]) raises ValueError).


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Parse a log line
# -----------------------------------------------------------------------------
LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")


def parse_log_line(line):
    # maxsplit=3 splits at most 3 times, so the message keeps its spaces:
    # ["2026-01-05", "10:00:00", "WARNING", "Disk almost full"]
    parts = line.split(maxsplit=3)
    if len(parts) < 4 or parts[2] not in LEVELS:
        return None
    return parts[2], parts[3]


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Count log levels
# -----------------------------------------------------------------------------
def count_levels(lines):
    counts = {}
    for line in lines:
        parsed = parse_log_line(line)
        if parsed is None:
            continue                      # skip lines we can't understand
        level = parsed[0]
        counts[level] = counts.get(level, 0) + 1
    return counts

# PRO VERSION: collections.Counter with a generator expression:
#     parsed = (parse_log_line(line) for line in lines)
#     return dict(Counter(p[0] for p in parsed if p))


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Build a configured logger
# -----------------------------------------------------------------------------
def make_logger(name, level):
    logger = logging.getLogger(name)      # same name -> the SAME logger object every time
    logger.setLevel(level)
    logger.propagate = False              # don't ALSO pass messages to the root logger
    # GOTCHA: adding a handler on every call is a classic bug - each message
    # then prints once per call. Only add one if there isn't one yet.
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(logging.Formatter("%(levelname)s:%(name)s:%(message)s"))
        logger.addHandler(handler)
    return logger

# PRO VERSION: applications usually configure logging ONCE at start-up with
# logging.config.dictConfig(...), and modules just do
#     logger = logging.getLogger(__name__)
# without adding handlers at all.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Log an exception properly
# -----------------------------------------------------------------------------
def safe_divide(a, b, logger):
    try:
        return a / b
    except ZeroDivisionError:
        # .exception() = .error() + the traceback of the exception being handled.
        # Passing a and b as ARGUMENTS (not an f-string) keeps formatting lazy.
        logger.exception("could not divide %s by %s", a, b)
        return None

# GOTCHA: don't use a bare "except:" or "except Exception: pass" - swallowing
# errors silently makes bugs invisible. Catch the specific error and log it.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A JSON formatter
# -----------------------------------------------------------------------------
class JsonFormatter(logging.Formatter):
    def format(self, record):
        data = {
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),   # msg % args -> the final text
        }
        # extra={"user": "ana"} becomes an ATTRIBUTE on the record.
        if hasattr(record, "user"):
            data["user"] = record.user
        return json.dumps(data)

# PRO VERSION: also include a timestamp (self.formatTime(record)) and, when
# record.exc_info is set, the traceback via self.formatException(record.exc_info).
# Libraries like structlog or python-json-logger do all this for you.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A logging decorator
# -----------------------------------------------------------------------------
# Three layers: log_calls(logger) -> decorator(func) -> wrapper(*args, **kwargs).
# This is the "decorator with arguments" pattern from Day 28.
def log_calls(logger):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            shown = [repr(arg) for arg in args] + [f"{key}={value!r}" for key, value in kwargs.items()]
            logger.debug("calling %s(%s)", func.__name__, ", ".join(shown))
            try:
                result = func(*args, **kwargs)
            except Exception as error:
                logger.error("%s raised %s", func.__name__, type(error).__name__)
                raise                     # bare raise re-raises the SAME exception
            logger.debug("%s returned %r", func.__name__, result)
            return result
        return wrapper
    return decorator

# PRO TIP: if building the argument text were expensive, you could skip it
# entirely when DEBUG is disabled:   if logger.isEnabledFor(logging.DEBUG): ...


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
class _ListHandler(logging.Handler):
    """Collects log records in a list so tests can inspect them."""

    def __init__(self):
        super().__init__(level=logging.DEBUG)
        self.records = []

    def emit(self, record):
        self.records.append(record)


def _capture(name):
    logger = logging.getLogger(name)
    logger.handlers.clear()
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    handler = _ListHandler()
    logger.addHandler(handler)
    return logger, handler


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
    assert average([2, 4, 6]) == 4.0, f"average([2, 4, 6]) should be 4.0, got {average([2, 4, 6])}"
    assert average([5]) == 5.0, "average([5]) should be 5.0"


def _test_ex2():
    assert find_max([3, 9, 2]) == 9, "find_max([3, 9, 2]) should be 9"
    assert find_max([-5, -2, -9]) == -2, f"find_max([-5, -2, -9]) should be -2, got {find_max([-5, -2, -9])}"


def _test_ex3():
    line = "2026-01-05 10:00:00 WARNING Disk almost full"
    assert parse_log_line(line) == ("WARNING", "Disk almost full"), f"got {parse_log_line(line)!r}"
    assert parse_log_line("2026-01-05 10:00:00 ERROR Disk full") == ("ERROR", "Disk full"), "ERROR line"
    assert parse_log_line("garbage") is None, "too few parts -> None"
    assert parse_log_line("2026-01-05 10:00:00 LOUD hello") is None, "unknown level -> None"


def _test_ex4():
    lines = [
        "2026-01-05 10:00:00 INFO Started",
        "2026-01-05 10:00:01 ERROR Disk full",
        "not a log line",
        "2026-01-05 10:00:02 INFO Stopped",
    ]
    assert count_levels(lines) == {"INFO": 2, "ERROR": 1}, f"got {count_levels(lines)!r}"
    assert count_levels([]) == {}, "no lines -> {}"


def _test_ex5():
    logger = make_logger("day42.exercise5", logging.DEBUG)
    make_logger("day42.exercise5", logging.DEBUG)          # second call
    assert isinstance(logger, logging.Logger), "make_logger should return a Logger"
    assert logger.name == "day42.exercise5", "use logging.getLogger(name)"
    assert logger.level == logging.DEBUG, "set the logger's level"
    assert len(logger.handlers) == 1, f"there should be exactly 1 handler, found {len(logger.handlers)}"
    handler = logger.handlers[0]
    assert isinstance(handler, logging.StreamHandler) and handler.stream is sys.stderr, "use StreamHandler(sys.stderr)"
    assert handler.formatter is not None and handler.formatter._fmt == "%(levelname)s:%(name)s:%(message)s", \
        "use the formatter '%(levelname)s:%(name)s:%(message)s'"
    assert logger.propagate is False, "set propagate = False"


def _test_ex6():
    logger, handler = _capture("day42.exercise6")
    assert safe_divide(10, 4, logger) == 2.5, "safe_divide(10, 4, logger) should be 2.5"
    assert handler.records == [], "nothing should be logged for a normal division"
    assert safe_divide(1, 0, logger) is None, "dividing by zero should return None"
    assert len(handler.records) == 1, "exactly one record should be logged"
    record = handler.records[0]
    assert record.levelno == logging.ERROR, "logger.exception() logs at ERROR level"
    assert record.exc_info is not None, "use logger.exception() so the traceback is attached"
    assert record.getMessage() == "could not divide 1 by 0", f"message should be 'could not divide 1 by 0', got {record.getMessage()!r}"


def _test_ex7():
    record = logging.LogRecord("app", logging.WARNING, __file__, 1, "Disk %s%% full", (91,), None)
    output = JsonFormatter().format(record)
    assert isinstance(output, str), "format() must return a string"
    assert json.loads(output) == {"level": "WARNING", "logger": "app", "message": "Disk 91% full"}, f"got {output}"
    record.user = "ana"
    assert json.loads(JsonFormatter().format(record)).get("user") == "ana", "include 'user' when the record has it"


def _test_ex8():
    logger, handler = _capture("day42.exercise8")
    decorator = log_calls(logger)
    assert callable(decorator), "log_calls(logger) should return a decorator"

    @decorator
    def add(a, b):
        return a + b

    @decorator
    def divide(a, b):
        return a / b

    assert add(2, 3) == 5, "the decorated function should still return its result"
    assert add.__name__ == "add", "use functools.wraps"
    messages = [(r.levelname, r.getMessage()) for r in handler.records]
    assert messages == [("DEBUG", "calling add(2, 3)"), ("DEBUG", "add returned 5")], f"got {messages}"
    handler.records.clear()
    try:
        divide(1, 0)
    except ZeroDivisionError:
        pass
    else:
        raise AssertionError("the exception should be re-raised")
    assert ("ERROR", "divide raised ZeroDivisionError") in [(r.levelname, r.getMessage()) for r in handler.records], \
        "log 'divide raised ZeroDivisionError' at ERROR level"


if __name__ == "__main__":
    print("Day 42 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Debug: the average", _test_ex1),
        _check("Exercise 2 - Debug: the maximum", _test_ex2),
        _check("Exercise 3 - Parse a log line", _test_ex3),
        _check("Exercise 4 - Count log levels", _test_ex4),
        _check("Exercise 5 - Build a configured logger", _test_ex5),
        _check("Exercise 6 - Log an exception properly", _test_ex6),
        _check("Exercise 7 - A JSON formatter", _test_ex7),
        _check("Exercise 8 - A logging decorator", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
