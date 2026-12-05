"""
Day 22 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Safe integer conversion
# -----------------------------------------------------------------------------
def to_int(value, default=None):
    """Return int(value), or default on ValueError/TypeError."""
    try:
        return int(value)
    except (ValueError, TypeError):   # "abc" -> ValueError, None or [1] -> TypeError
        return default

# GOTCHA: `except Exception:` would also hide unrelated bugs. Catch exactly
# the two errors int() raises for bad input.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Safe division
# -----------------------------------------------------------------------------
def safe_divide(a, b):
    """Return a / b, or None when b is zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return None
    # A TypeError (e.g. dividing by "x") is NOT caught on purpose: that's a
    # programming mistake the caller should hear about, not a normal case.

# PRO TIP: returning None for errors is acceptable for a tiny helper, but in
# larger code, letting ZeroDivisionError propagate (or raising your own
# exception) is often clearer - callers can't forget to check for None.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Validate an age (raise)
# -----------------------------------------------------------------------------
def validate_age(age):
    """Return age, or raise TypeError/ValueError for bad input."""
    # bool is a SUBCLASS of int (True == 1), so isinstance(True, int) is True.
    # We exclude it explicitly.
    if not isinstance(age, int) or isinstance(age, bool):
        raise TypeError(f"age must be an int, not {type(age).__name__}")
    if not 0 <= age <= 150:           # chained comparison reads like maths
        raise ValueError(f"age must be between 0 and 150, got {age}")
    return age

# WHY TypeError vs ValueError: TypeError means "wrong kind of thing"
# ("30" or 30.5), ValueError means "right kind, unacceptable value" (-1).
# Following this convention lets callers handle each case appropriately.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Get an item with a default (EAFP)
# -----------------------------------------------------------------------------
def get_item(container, key, default=None):
    """Return container[key] or default, for dicts and lists alike."""
    try:
        return container[key]
    except LookupError:      # the parent of both KeyError and IndexError
        return default

# PRO TIP: this is EAFP and duck typing together - we don't check whether
# `container` is a dict or a list; anything supporting [] works. Catching
# the parent class LookupError covers both failure modes in one handler.
# For dicts alone, container.get(key, default) is the idiomatic choice.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Parse a list of scores, collecting errors
# -----------------------------------------------------------------------------
def parse_scores(lines):
    """Return (scores, errors) - keep going past bad lines."""
    scores = []
    errors = []
    for line_number, text in enumerate(lines, start=1):
        try:
            score = int(text)                    # int(" 75 ") works; "3.5" and "abc" raise
        except ValueError:
            errors.append((line_number, text))
            continue                             # skip to the next line
        if 0 <= score <= 100:
            scores.append(score)
        else:
            errors.append((line_number, text))   # a number, but out of range
    return scores, errors

# WHY continue (or else): the range check must only run when int() worked.
# An equivalent layout uses try/except/else:
#     try:
#         score = int(text)
#     except ValueError:
#         errors.append(...)
#     else:
#         ...range check...
# PRO TIP: "collect all errors, then report" is how good validators and
# compilers behave - users hate fixing one error per run. Python 3.11's
# ExceptionGroup lets you RAISE all of them together.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A custom exception hierarchy
# -----------------------------------------------------------------------------
class InventoryError(Exception):
    """Base class for every inventory problem."""


class UnknownItemError(InventoryError):
    """The item isn't in the stock at all."""


class OutOfStockError(InventoryError):
    """Not enough items in stock."""

    def __init__(self, item, requested, available):
        self.item = item
        self.requested = requested
        self.available = available
        super().__init__(f"only {available} {item} left, {requested} requested")


def remove_stock(stock, item, quantity):
    """Remove quantity of item from stock and return what's left."""
    if quantity <= 0:
        raise ValueError(f"quantity must be positive, got {quantity}")
    try:
        available = stock[item]
    except KeyError:
        # `from None`: the KeyError is an implementation detail - our own,
        # clearer exception says everything the caller needs.
        raise UnknownItemError(f"no {item!r} in stock") from None
    if quantity > available:
        raise OutOfStockError(item, quantity, available)
    # Only modify the stock AFTER every check passed.
    stock[item] = available - quantity
    return stock[item]

# PRO VERSION: multiple inheritance lets your exceptions ALSO fit standard
# categories, so generic code keeps working:
#     class UnknownItemError(InventoryError, KeyError): ...
# Now `except KeyError:` in some older caller still catches it.
# (KeyError's str() adds quotes around the message - a known quirk.)


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Exception chaining in a config loader
# -----------------------------------------------------------------------------
class ConfigError(Exception):
    """The configuration text is invalid."""


def load_config(text):
    """Parse key=value lines into {"host": str, "port": int}."""
    settings = {}
    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition("=")    # never raises, unlike split + unpack
        if not sep:
            raise ConfigError(f"line {line_number}: expected key=value, got {raw_line!r}")
        settings[key.strip()] = value.strip()

    try:
        raw_port = settings["port"]
    except KeyError as error:
        raise ConfigError("missing required setting 'port'") from error
    try:
        port = int(raw_port)
    except ValueError as error:
        raise ConfigError(f"'port' must be a whole number, got {raw_port!r}") from error

    return {"host": settings.get("host", "localhost"), "port": port}

# WHY chain: the caller gets ONE exception type to handle (ConfigError),
# while the traceback - and error.__cause__ - still shows the low-level
# reason. That's the standard way to translate errors at a module boundary.
# PRO VERSION: for real projects use a standard format and parser:
# configparser (INI), tomllib (TOML, read-only, 3.11+), or json. Validate
# the result with a dataclass or a library like pydantic.
# PRO TIP: on 3.11+ you could also error.add_note(f"in file {path}") as the
# exception travels up through code that knows the file name.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A retry helper
# -----------------------------------------------------------------------------
def retry(func, attempts=3, exceptions=(Exception,)):
    """Call func(), retrying on the given exceptions."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    for attempt in range(1, attempts + 1):
        try:
            return func()                  # success -> return immediately
        except exceptions:                 # `except` accepts a TUPLE of types
            if attempt == attempts:
                raise                      # out of attempts: re-raise the LAST error
            # otherwise loop around and try again
    # Not reachable: the loop either returns or raises.

# WHY a bare `raise`: it re-raises the current exception with its original
# traceback intact, which is exactly what the caller needs for debugging.
# Errors NOT in `exceptions` aren't caught at all, so they propagate at once.
# PRO VERSION: production retry logic adds exponential backoff with jitter
# (time.sleep(base * 2 ** attempt + random.random())) so many clients don't
# hammer a recovering server at the same moment, plus logging of each
# failure. On Day 28 you'll turn this into a @retry(...) decorator; libraries
# like tenacity offer a full-featured version.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 22 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
