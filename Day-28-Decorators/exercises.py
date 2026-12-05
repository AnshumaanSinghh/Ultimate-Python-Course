"""
Day 28 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Every decorator you write should:
  - accept *args and **kwargs in its wrapper,
  - return the wrapped function's result,
  - use @functools.wraps(func) so the name and docstring survive.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import functools
import time
from collections import deque


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - @shout: uppercase the result
# -----------------------------------------------------------------------------
def shout(func):
    """Decorator: call func and return its (string) result in UPPERCASE.

    @shout
    def greet(name):
        return f"hello {name}"

    greet("ana")  ->  'HELLO ANA'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - @count_calls: count how often a function runs
# -----------------------------------------------------------------------------
def count_calls(func):
    """Decorator: the wrapper gets an attribute `calls` that starts at 0 and
    goes up by 1 every time the decorated function is called.

    @count_calls
    def ping(): return "pong"

    ping(); ping()
    ping.calls  ->  2
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - @logged with functools.wraps
# -----------------------------------------------------------------------------
LOG = []   # the decorator appends one string per call to this list


def logged(func):
    """Decorator: after each call, append a string like "add(2, 3) -> 5" to LOG
    (positional arguments only, shown with repr). The decorated function must
    keep its original __name__ and __doc__ (use functools.wraps).

    @logged
    def add(a, b): return a + b

    add(2, 3)   ->  5, and LOG[-1] == "add(2, 3) -> 5"
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - @repeat(n): a decorator with arguments
# -----------------------------------------------------------------------------
def repeat(n):
    """Decorator factory: @repeat(3) calls the function 3 times per call and
    returns a LIST of the results.

    @repeat(3)
    def roll(): return 4

    roll()  ->  [4, 4, 4]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - @memoize by hand
# -----------------------------------------------------------------------------
def memoize(func):
    """Decorator: remember results by POSITIONAL arguments, so the real function
    runs only once per distinct set of arguments. Expose the dict used as
    `wrapper.cache` (keys are the args tuples). Don't use functools.lru_cache!

    @memoize
    def square(x): return x * x

    square(4); square(4)
    square.cache  ->  {(4,): 16}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - @retry(times, exceptions)
# -----------------------------------------------------------------------------
def retry(times, exceptions=(Exception,)):
    """Decorator factory: call the function up to `times` attempts in total.
    If it raises one of `exceptions`, try again; once the attempts run out,
    re-raise the LAST exception. Other exception types are NOT retried.

    @retry(times=3, exceptions=(ConnectionError,))
    def fetch(): ...
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - @register with or without a name
# -----------------------------------------------------------------------------
REGISTRY = {}


def register(name_or_func=None):
    """Register functions in REGISTRY. Must support BOTH forms:

    @register                 # key = the function's __name__
    def hello(): ...

    @register("bye-bye")      # key = the given name
    def bye(): ...

    The function itself is returned unchanged (no wrapper), so REGISTRY[key]
    is the original function.
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - @rate_limit with an injectable clock
# -----------------------------------------------------------------------------
def rate_limit(max_calls, period, clock=time.monotonic):
    """Decorator factory: allow at most `max_calls` calls in any rolling window
    of `period` seconds. A call that would exceed the limit raises
    RuntimeError("rate limit exceeded") and is NOT counted.
    `clock` is a function returning the current time in seconds (tests pass a
    fake clock so they don't have to sleep).

    Hint: keep the times of recent calls in a deque and drop the ones that are
    `period` or more seconds old.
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


def _test_ex1():
    @shout
    def greet(name):
        """Say hello."""
        return f"hello {name}"

    assert greet("ana") == "HELLO ANA", "greet('ana') should return 'HELLO ANA'"
    assert greet.__name__ == "greet", "use functools.wraps to keep the name"


def _test_ex2():
    @count_calls
    def ping():
        return "pong"

    assert ping.calls == 0, "calls should start at 0"
    assert ping() == "pong", "the wrapper must return the original result"
    ping()
    assert ping.calls == 2, f"after 2 calls, calls should be 2 (got {ping.calls})"


def _test_ex3():
    LOG.clear()

    @logged
    def add(a, b):
        """Add two numbers."""
        return a + b

    assert add(2, 3) == 5, "add(2, 3) should still return 5"
    add("x", "y")
    assert LOG == ["add(2, 3) -> 5", "add('x', 'y') -> 'xy'"], f"LOG is {LOG!r}"
    assert add.__name__ == "add" and add.__doc__ == "Add two numbers.", "use functools.wraps"


def _test_ex4():
    @repeat(3)
    def roll():
        return 4

    assert roll() == [4, 4, 4], "roll() should return [4, 4, 4]"
    counter = []

    @repeat(2)
    def tick(label):
        counter.append(label)
        return len(counter)

    assert tick("t") == [1, 2], "arguments should be passed through on every repeat"
    assert tick.__name__ == "tick", "use functools.wraps"


def _test_ex5():
    real_calls = []

    @memoize
    def square(x):
        real_calls.append(x)
        return x * x

    assert square(4) == 16 and square(4) == 16 and square(5) == 25, "wrong results"
    assert real_calls == [4, 5], f"the real function should run once per argument, ran for {real_calls}"
    assert square.cache == {(4,): 16, (5,): 25}, f"square.cache is {getattr(square, 'cache', None)!r}"


def _test_ex6():
    attempts = []

    @retry(times=3, exceptions=(ConnectionError,))
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ConnectionError("try again")
        return "ok"

    assert flaky() == "ok" and len(attempts) == 3, "should succeed on the 3rd attempt"

    @retry(times=2, exceptions=(ConnectionError,))
    def always_fails():
        attempts.append(1)
        raise ConnectionError("down")

    attempts.clear()
    try:
        always_fails()
    except ConnectionError:
        pass
    else:
        raise AssertionError("after the last attempt the exception must be re-raised")
    assert len(attempts) == 2, f"times=2 means 2 attempts in total, got {len(attempts)}"

    @retry(times=5, exceptions=(ConnectionError,))
    def wrong_kind():
        attempts.append(1)
        raise ValueError("not retried")

    attempts.clear()
    try:
        wrong_kind()
    except ValueError:
        pass
    assert len(attempts) == 1, "other exception types must not be retried"


def _test_ex7():
    REGISTRY.clear()

    @register
    def hello():
        return "hi"

    @register("bye-bye")
    def bye():
        return "bye"

    assert set(REGISTRY) == {"hello", "bye-bye"}, f"REGISTRY keys are {sorted(REGISTRY)}"
    assert REGISTRY["hello"] is hello and hello() == "hi", "@register must return the original function"
    assert REGISTRY["bye-bye"] is bye and bye() == "bye", "@register('name') must return the original function"


def _test_ex8():
    now = [100.0]

    @rate_limit(max_calls=2, period=10, clock=lambda: now[0])
    def api():
        return "data"

    assert api() == "data" and api() == "data", "the first 2 calls are allowed"
    try:
        api()
    except RuntimeError:
        pass
    else:
        raise AssertionError("the 3rd call within 10 seconds must raise RuntimeError")
    now[0] = 109.9
    try:
        api()
    except RuntimeError:
        pass
    else:
        raise AssertionError("still inside the 10-second window at t=109.9")
    now[0] = 110.0
    assert api() == "data", "at t=110 the first calls are 10s old, so a call is allowed again"
    assert api.__name__ == "api", "use functools.wraps"


if __name__ == "__main__":
    print("Day 28 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - @shout", _test_ex1),
        _check("Exercise 2 - @count_calls", _test_ex2),
        _check("Exercise 3 - @logged", _test_ex3),
        _check("Exercise 4 - @repeat(n)", _test_ex4),
        _check("Exercise 5 - @memoize", _test_ex5),
        _check("Exercise 6 - @retry", _test_ex6),
        _check("Exercise 7 - @register", _test_ex7),
        _check("Exercise 8 - @rate_limit", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
