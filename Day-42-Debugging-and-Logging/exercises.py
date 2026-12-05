"""
Day 42 - Exercises
==================

How to work through this file
-----------------------------
1. Exercises 1-2 contain BUGGY code. Find the bug (print, f"{x=}", or
   breakpoint()) and fix it. The other exercises have stubs to fill in.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import functools  # noqa: F401  (useful for Exercise 8)
import json  # noqa: F401  (useful for Exercise 7)
import logging
import sys  # noqa: F401


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Debug: the average is wrong
# average([2, 4, 6]) should be 4.0 but this returns 3.33... Find and fix the bug.
# Tip: add  print(f"{i=} {total=}")  inside the loop and run the file.
# -----------------------------------------------------------------------------
def average(numbers):
    total = 0
    for i in range(1, len(numbers)):
        total += numbers[i]
    return total / len(numbers)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Debug: the maximum is wrong for negative numbers
# find_max([3, 9, 2]) works, but find_max([-5, -2, -9]) returns 0 instead of -2.
# Fix it without using the built-in max().
# -----------------------------------------------------------------------------
def find_max(numbers):
    biggest = 0
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Parse a log line
# Log lines look like:  "2026-01-05 10:00:00 WARNING Disk almost full"
# (date, time, level, then the message - which may contain spaces).
# Return (level, message). Return None if the line has fewer than 4 parts or
# the level isn't one of DEBUG, INFO, WARNING, ERROR, CRITICAL.
#     parse_log_line("2026-01-05 10:00:00 ERROR Disk full") -> ("ERROR", "Disk full")
# -----------------------------------------------------------------------------
LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")


def parse_log_line(line):
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Count log levels
# Given a list of log lines, return a dict counting each level. Skip lines
# that parse_log_line() can't parse.
#     count_levels([...two INFO lines, one ERROR line, one junk line...])
#         -> {"INFO": 2, "ERROR": 1}
# -----------------------------------------------------------------------------
def count_levels(lines):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Build a configured logger
# make_logger(name, level) returns logging.getLogger(name) configured with:
#   - the given level (e.g. logging.DEBUG)
#   - EXACTLY ONE StreamHandler writing to sys.stderr, with the formatter
#         logging.Formatter("%(levelname)s:%(name)s:%(message)s")
#   - propagate = False (so messages aren't printed twice by the root logger)
# Calling make_logger twice with the same name must NOT add a second handler.
# -----------------------------------------------------------------------------
def make_logger(name, level):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Log an exception properly
# safe_divide(a, b, logger) returns a / b. If b is zero, it must NOT crash:
# log the problem with logger.exception("could not divide %s by %s", a, b)
# (so the traceback is included) and return None.
# -----------------------------------------------------------------------------
def safe_divide(a, b, logger):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A JSON formatter
# Write JsonFormatter.format(record) so each log record becomes ONE line of JSON:
#     {"level": "WARNING", "logger": "app", "message": "Disk 91% full"}
# - "message" must be the FINAL message: use record.getMessage(), which fills
#   in %s arguments.
# - If the record has a "user" attribute (logger.info(..., extra={"user": "ana"})),
#   include it as "user". Otherwise leave the key out.
# -----------------------------------------------------------------------------
class JsonFormatter(logging.Formatter):
    def format(self, record):
        pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A logging decorator
# log_calls(logger) returns a decorator. Each call of a decorated function
# logs at DEBUG level:
#     "calling add(2, 3)"        before the call (args only, comma-separated reprs)
#     "add returned 5"           after it
# If the function raises, log at ERROR level  "add raised ZeroDivisionError"
# and re-raise the exception. Keep the function's name (functools.wraps).
# -----------------------------------------------------------------------------
def log_calls(logger):
    pass  # TODO


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    print("Day 42 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
