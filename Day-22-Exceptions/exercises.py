"""
Day 22 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Safe integer conversion
# -----------------------------------------------------------------------------
def to_int(value, default=None):
    """Return int(value), or `default` if the conversion fails with a
    ValueError or TypeError.

    >>> to_int("42")
    42
    >>> to_int("forty-two", default=0)
    0
    >>> to_int(None) is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Safe division
# -----------------------------------------------------------------------------
def safe_divide(a, b):
    """Return a / b, or None if b is zero.
    Use try/except ZeroDivisionError (EAFP) - not `if b == 0`.

    >>> safe_divide(10, 4)
    2.5
    >>> safe_divide(1, 0) is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Validate an age (raise)
# -----------------------------------------------------------------------------
def validate_age(age):
    """Return age if it's valid. Otherwise RAISE:
    - TypeError  if age is not an int (True/False don't count as ints here)
    - ValueError if age is below 0 or above 150
    Include the bad value in the error message.

    >>> validate_age(30)
    30
    >>> validate_age(-1)
    Traceback (most recent call last):
    ValueError: age must be between 0 and 150, got -1
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Get an item with a default (EAFP)
# -----------------------------------------------------------------------------
def get_item(container, key, default=None):
    """Return container[key], or `default` if that fails because the key or
    index doesn't exist. It must work for BOTH dicts and lists.

    Hint: KeyError and IndexError share a parent class.

    >>> get_item({"a": 1}, "a")
    1
    >>> get_item({"a": 1}, "z", "none")
    'none'
    >>> get_item([10, 20], 5, -1)
    -1
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Parse a list of scores, collecting errors
# -----------------------------------------------------------------------------
def parse_scores(lines):
    """Turn a list of strings into scores. Return a tuple (scores, errors):
    - scores: a list of the valid scores as ints, in order
    - errors: a list of (line_number, original_text) tuples for every line
      that is not a whole number OR is outside 0-100. Line numbers start at 1.
    Surrounding spaces are fine (" 90 " is valid). Don't stop at the first
    bad line - keep going and collect them all.

    >>> parse_scores(["90", "abc", " 75 ", "101", "60"])
    ([90, 75, 60], [(2, 'abc'), (4, '101')])
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A custom exception hierarchy
# -----------------------------------------------------------------------------
class InventoryError(Exception):
    """Base class for every inventory problem. (Given - don't change.)"""


# TODO (part 1): define a class called UnknownItemError that is a subclass
#                of InventoryError. It only needs one line plus `pass`
#                (look at section 6 of lesson.py).


class OutOfStockError(InventoryError):
    """Not enough items in stock. (Given - don't change.)"""

    def __init__(self, item, requested, available):
        self.item = item
        self.requested = requested
        self.available = available
        super().__init__(f"only {available} {item} left, {requested} requested")


def remove_stock(stock, item, quantity):
    """TODO (part 2): remove `quantity` of `item` from the `stock` dict and
    return how many are left. Raise:
    - ValueError       if quantity is not positive (0 or less)
    - UnknownItemError if the item isn't in stock at all
    - OutOfStockError  if there aren't enough (stock must stay unchanged)

    >>> stock = {"apple": 5}
    >>> remove_stock(stock, "apple", 2)
    3
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Exception chaining in a config loader
# -----------------------------------------------------------------------------
class ConfigError(Exception):
    """The configuration text is invalid. (Given - don't change.)"""


def load_config(text):
    """Parse config text made of `key=value` lines and return a dict
    {"host": <str>, "port": <int>}.

    - Ignore blank lines and lines starting with "#".
    - Spaces around keys and values are removed.
    - "host" is optional and defaults to "localhost".
    - Raise ConfigError (with a helpful message) when:
        * a line has no "="           -> message must mention the line number,
                                         e.g. "line 2: expected key=value"
        * "port" is missing           -> chain it: raise ... from the KeyError
        * "port" isn't a whole number -> chain it: raise ... from the ValueError

    >>> load_config("host = example.com\\nport = 8080")
    {'host': 'example.com', 'port': 8080}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A retry helper
# -----------------------------------------------------------------------------
def retry(func, attempts=3, exceptions=(Exception,)):
    """Call func() (with no arguments) and return its result. If it raises
    one of the exception types in `exceptions`, call it again, up to
    `attempts` calls in total. If every attempt fails, re-raise the LAST
    exception. Exceptions NOT listed in `exceptions` must propagate
    immediately, without retrying.

    >>> calls = []
    >>> def flaky():
    ...     calls.append(1)
    ...     if len(calls) < 3:
    ...         raise ConnectionError("network down")
    ...     return "ok"
    >>> retry(flaky, attempts=5, exceptions=(ConnectionError,))
    'ok'
    >>> len(calls)
    3
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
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


def _raises(exception_type, func, *args):
    """Return the exception func(*args) raised, or fail if it didn't raise
    the expected type."""
    try:
        func(*args)
    except exception_type as error:
        return error
    except Exception as error:
        raise AssertionError(
            f"expected {exception_type.__name__}, but got {type(error).__name__}: {error}"
        ) from None
    raise AssertionError(f"expected {exception_type.__name__} to be raised, but nothing was raised")


def _test_ex1():
    assert to_int("42") == 42, f"to_int('42') should be 42, got {to_int('42')!r}"
    assert to_int(" 7 ") == 7, "to_int(' 7 ') should be 7 (int() ignores surrounding spaces)"
    assert to_int("forty-two", default=0) == 0, "a bad string should return the default"
    assert to_int(None) is None, "to_int(None) should return the default (None)"
    assert to_int([1], default=-1) == -1, "a list can't be converted - return the default"


def _test_ex2():
    assert safe_divide(10, 4) == 2.5, f"safe_divide(10, 4) should be 2.5, got {safe_divide(10, 4)!r}"
    assert safe_divide(1, 0) is None, "dividing by zero should return None"
    _raises(TypeError, safe_divide, 1, "x")   # other errors must NOT be swallowed


def _test_ex3():
    assert validate_age(30) == 30, "validate_age(30) should return 30"
    assert validate_age(0) == 0 and validate_age(150) == 150, "0 and 150 are both valid"
    error = _raises(ValueError, validate_age, -1)
    assert "-1" in str(error), "the error message should include the bad value"
    _raises(ValueError, validate_age, 151)
    _raises(TypeError, validate_age, "30")
    _raises(TypeError, validate_age, 30.5)
    _raises(TypeError, validate_age, True)


def _test_ex4():
    assert get_item({"a": 1}, "a") == 1, "existing dict key should return its value"
    assert get_item({"a": 1}, "z", "none") == "none", "missing dict key should return the default"
    assert get_item([10, 20], 1) == 20, "existing list index should return its value"
    assert get_item([10, 20], 5, -1) == -1, "missing list index should return the default"
    assert get_item([10, 20], -1) == 20, "negative indexes still work"


def _test_ex5():
    got = parse_scores(["90", "abc", " 75 ", "101", "60"])
    expected = ([90, 75, 60], [(2, "abc"), (4, "101")])
    assert got == expected, f"expected {expected}, got {got!r}"
    assert parse_scores([]) == ([], []), "an empty list should give ([], [])"
    got = parse_scores(["-5", "3.5", "100", "0"])
    assert got == ([100, 0], [(1, "-5"), (2, "3.5")]), f"check negatives and decimals, got {got!r}"


def _test_ex6():
    unknown = globals().get("UnknownItemError")
    assert isinstance(unknown, type), "define a class named UnknownItemError (part 1)"
    assert issubclass(unknown, InventoryError), "UnknownItemError must be a subclass of InventoryError"
    stock = {"apple": 5, "pear": 1}
    assert remove_stock(stock, "apple", 2) == 3, "removing 2 of 5 apples should leave 3"
    assert stock["apple"] == 3, "the stock dict should be updated"
    _raises(unknown, remove_stock, stock, "kiwi", 1)
    error = _raises(OutOfStockError, remove_stock, stock, "pear", 4)
    assert (error.item, error.requested, error.available) == ("pear", 4, 1), "pass item, requested, available"
    assert stock["pear"] == 1, "a failed removal must leave the stock unchanged"
    _raises(ValueError, remove_stock, stock, "apple", 0)
    _raises(InventoryError, remove_stock, stock, "kiwi", 1)   # the base class catches it too


def _test_ex7():
    got = load_config("# my server\nhost = example.com\n\nport = 8080\n")
    assert got == {"host": "example.com", "port": 8080}, f"expected {{'host': 'example.com', 'port': 8080}}, got {got!r}"
    assert load_config("port=80") == {"host": "localhost", "port": 80}, "host should default to 'localhost'"

    error = _raises(ConfigError, load_config, "host=x\nthis line is broken\nport=1")
    assert "line 2" in str(error), f"the message should mention 'line 2', got {str(error)!r}"

    error = _raises(ConfigError, load_config, "host=x")
    assert isinstance(error.__cause__, KeyError), "missing port: use `raise ConfigError(...) from <the KeyError>`"

    error = _raises(ConfigError, load_config, "port=eighty")
    assert isinstance(error.__cause__, ValueError), "bad port: use `raise ConfigError(...) from <the ValueError>`"


def _test_ex8():
    calls = []

    def flaky():
        calls.append(1)
        if len(calls) < 3:
            raise ConnectionError("network down")
        return "ok"

    assert retry(flaky, attempts=5, exceptions=(ConnectionError,)) == "ok", "should return func's result"
    assert len(calls) == 3, f"flaky should be called 3 times, was called {len(calls)}"

    attempts_made = []

    def always_fails():
        attempts_made.append(1)
        raise TimeoutError(f"attempt {len(attempts_made)}")

    error = _raises(TimeoutError, retry, always_fails, 4, (TimeoutError,))
    assert len(attempts_made) == 4, f"should try exactly 4 times, tried {len(attempts_made)}"
    assert str(error) == "attempt 4", "re-raise the LAST exception"

    other_calls = []

    def wrong_error():
        other_calls.append(1)
        raise KeyError("not retryable")

    _raises(KeyError, retry, wrong_error, 5, (ConnectionError,))
    assert len(other_calls) == 1, "exceptions not in `exceptions` must NOT be retried"


if __name__ == "__main__":
    print("Day 22 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Safe integer conversion", _test_ex1),
        _check("Exercise 2 - Safe division", _test_ex2),
        _check("Exercise 3 - Validate an age", _test_ex3),
        _check("Exercise 4 - Get an item with a default", _test_ex4),
        _check("Exercise 5 - Parse scores", _test_ex5),
        _check("Exercise 6 - Custom exception hierarchy", _test_ex6),
        _check("Exercise 7 - Config loader with chaining", _test_ex7),
        _check("Exercise 8 - Retry helper", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
