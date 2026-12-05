"""
Day 28 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import functools
import time
from collections import deque


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - @shout: uppercase the result
# -----------------------------------------------------------------------------
def shout(func):
    """Return func's string result in uppercase."""
    @functools.wraps(func)                 # keep func's name and docstring
    def wrapper(*args, **kwargs):          # accept whatever func accepts
        return func(*args, **kwargs).upper()   # call it, then transform the result
    return wrapper                         # the decorator returns the wrapper


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - @count_calls: count how often a function runs
# -----------------------------------------------------------------------------
def count_calls(func):
    """Track how many times the decorated function is called."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1                 # functions are objects - they can have attributes!
        return func(*args, **kwargs)
    wrapper.calls = 0                      # set the starting value ONCE, at decoration time
    return wrapper

# PRO VERSION: a closure variable with `nonlocal` (Day 16) also works, but an
#              attribute lets callers READ the count, which is the point here.
# GOTCHA: with threads, `+= 1` isn't atomic. Use a threading.Lock (Day 44)
#         if many threads call the function at once.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - @logged with functools.wraps
# -----------------------------------------------------------------------------
LOG = []


def logged(func):
    """Append "name(args) -> result" to LOG after every call."""
    @functools.wraps(func)
    def wrapper(*args):
        result = func(*args)
        # repr() shows strings WITH quotes, so 'x' is clearly a string.
        arguments = ", ".join(repr(arg) for arg in args)
        LOG.append(f"{func.__name__}({arguments}) -> {result!r}")
        return result
    return wrapper

# PRO VERSION: in real code, use the logging module (Day 42) instead of a list:
#     logger.debug("%s(%s) -> %r", func.__name__, arguments, result)


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - @repeat(n): a decorator with arguments
# -----------------------------------------------------------------------------
def repeat(n):
    """@repeat(n) calls the function n times and returns a list of results."""
    def decorator(func):                   # this is the REAL decorator
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(n)]
        return wrapper
    return decorator                       # repeat(3) returns the decorator

# NOTE: @repeat(3) runs repeat(3) FIRST. Its result (decorator) is what
#       actually receives the function. That's why there are three levels.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - @memoize by hand
# -----------------------------------------------------------------------------
def memoize(func):
    """Cache results by positional arguments."""
    cache = {}                             # lives as long as the wrapper does (a closure)

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:              # args is a tuple, so it can be a dict key
            cache[args] = func(*args)      # compute ONCE and remember
        return cache[args]

    wrapper.cache = cache                  # expose it for inspection/testing
    return wrapper

# PRO VERSION: in real code just use @functools.cache (3.9+) or
#              @functools.lru_cache(maxsize=128) for a bounded cache.
# GOTCHA: `if args not in cache` + `cache[args]` does two lookups. A sentinel
#         does one:  result = cache.get(args, _MISSING)


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - @retry(times, exceptions)
# -----------------------------------------------------------------------------
def retry(times, exceptions=(Exception,)):
    """Retry on the given exceptions, up to `times` attempts in total."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)    # success -> leave immediately
                except exceptions:                  # ONLY these types are caught
                    if attempt == times:
                        raise                       # bare raise re-raises the current error
            # Not reached when times >= 1: the loop either returns or raises.
        return wrapper
    return decorator

# NOTE: `except exceptions:` accepts a tuple of exception classes, so anything
#       not in the tuple (like ValueError here) passes straight through.
# PRO VERSION: production retry logic adds exponential backoff with jitter:
#     time.sleep(base * 2 ** (attempt - 1) + random.uniform(0, base))


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - @register with or without a name
# -----------------------------------------------------------------------------
REGISTRY = {}


def register(name_or_func=None):
    """Support both @register and @register("name")."""
    def decorator(func, name=None):
        REGISTRY[name or func.__name__] = func
        return func                        # return the ORIGINAL - no wrapper

    if callable(name_or_func):
        # Used as @register (no brackets): Python passed the FUNCTION itself.
        return decorator(name_or_func)
    # Used as @register("name"): return a decorator that remembers the name.
    return lambda func: decorator(func, name_or_func)

# PRO TIP: this "callable check" is the standard trick. A cleaner modern
#          alternative is keyword-only configuration:
#     def register(func=None, *, name=None):
#         if func is None:
#             return functools.partial(register, name=name)
#         ...  # then call as @register or @register(name="x")


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - @rate_limit with an injectable clock
# -----------------------------------------------------------------------------
def rate_limit(max_calls, period, clock=time.monotonic):
    """Allow at most max_calls calls in any rolling `period`-second window."""
    def decorator(func):
        recent = deque()                   # timestamps of allowed calls, oldest first

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = clock()
            # Drop timestamps that have left the window (O(1) per pop from the left).
            while recent and now - recent[0] >= period:
                recent.popleft()
            if len(recent) >= max_calls:
                raise RuntimeError("rate limit exceeded")   # rejected calls aren't recorded
            recent.append(now)
            return func(*args, **kwargs)

        return wrapper
    return decorator

# PRO TIP: injecting `clock` makes time-based code testable without sleeping.
#          time.monotonic is the right default - it never jumps backwards when
#          the system clock is adjusted (Day 24).
# PRO TIP: this is the "sliding window log" algorithm. A "token bucket" uses
#          O(1) memory instead of storing every timestamp.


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
    print("Day 28 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
