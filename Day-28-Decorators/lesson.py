"""
Day 28 - Decorators
===================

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
"""

import functools
import inspect
import time


# =============================================================================
# 1. FUNCTIONS ARE OBJECTS
# =============================================================================
print("=" * 60)
print("1. Functions are objects")
print("=" * 60)


def greet(name):
    return f"Hello, {name}!"


say_hi = greet                   # NO brackets: we store the function itself
print("say_hi('Ana'):", say_hi("Ana"))   # works just like greet
print("same object?  ", say_hi is greet)  # True - two names, one function


def call_twice(func, value):     # a function can be passed IN...
    return [func(value), func(value)]


print("call_twice:   ", call_twice(greet, "Ben"))


def make_multiplier(factor):     # ...and RETURNED (a closure - Day 16)
    def multiply(x):
        return x * factor        # remembers `factor` from the outer call
    return multiply


triple = make_multiplier(3)
print("triple(7):    ", triple(7))   # 21


# =============================================================================
# 2. A DECORATOR BY HAND
# =============================================================================
print()
print("=" * 60)
print("2. A decorator by hand")
print("=" * 60)


def announce(func):
    """A decorator: takes a function, returns a new function that wraps it."""
    def wrapper():
        print(f"  -> about to run {func.__name__}")
        result = func()          # call the ORIGINAL function
        print(f"  <- finished {func.__name__}")
        return result            # hand its result back to the caller
    return wrapper               # return the wrapper (no brackets!)


def say_hello():
    return "hello"


say_hello = announce(say_hello)  # replace the name with the wrapped version
print("result:", say_hello())


# =============================================================================
# 3. THE @ SYNTAX
# =============================================================================
print()
print("=" * 60)
print("3. The @ syntax")
print("=" * 60)


@announce                        # exactly the same as: say_bye = announce(say_bye)
def say_bye():
    return "bye"


print("result:", say_bye())


# =============================================================================
# 4. ANY ARGUMENTS: *args AND **kwargs
# =============================================================================
print()
print("=" * 60)
print("4. Passing any arguments through")
print("=" * 60)


def show_args(func):
    def wrapper(*args, **kwargs):     # accept ANY positional and keyword arguments
        print(f"  {func.__name__} called with args={args} kwargs={kwargs}")
        return func(*args, **kwargs)  # pass them ALL on, unchanged
    return wrapper


@show_args
def add(a, b):
    return a + b


@show_args
def describe(name, *, age=None):
    return f"{name} ({age})"


print("add(2, b=3) ->", add(2, b=3))
print("describe ->   ", describe("Ana", age=31))


# =============================================================================
# 5. functools.wraps - KEEP THE ORIGINAL'S NAME AND DOCS
# =============================================================================
print()
print("=" * 60)
print("5. functools.wraps")
print("=" * 60)

# GOTCHA: our show_args wrapper has replaced add's identity!
print("add.__name__ without wraps:", add.__name__)   # wrapper  <- confusing!


def show_args_fixed(func):
    @functools.wraps(func)            # copy __name__, __doc__ ... from func
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@show_args_fixed
def multiply(a, b):
    """Return a times b."""
    return a * b


print("multiply.__name__ with wraps:", multiply.__name__)    # multiply
print("multiply.__doc__:            ", multiply.__doc__)      # Return a times b.
# PRO TIP: wraps also stores the original as __wrapped__, and inspect follows it:
print("inspect.signature(multiply): ", inspect.signature(multiply))   # (a, b)


# =============================================================================
# 6. PRACTICAL DECORATORS: timer, logger, cache
# =============================================================================
print()
print("=" * 60)
print("6. Practical decorators")
print("=" * 60)


def timer(func):
    """Print how long each call takes."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:                       # runs even if func raises an exception
            elapsed = time.perf_counter() - start
            print(f"  [timer] {func.__name__} took {elapsed:.4f}s")
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))


print("slow_sum:", slow_sum(1_000_000))

call_log = []                          # a list the decorator writes into


def log_calls(func):
    """Record every call and its result."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        arguments = ", ".join([repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()])
        call_log.append(f"{func.__name__}({arguments}) -> {result!r}")
        return result
    return wrapper


@log_calls
def power(base, exp=2):
    return base ** exp


power(3)
power(2, exp=10)
print("call_log:", call_log)

# Python's built-in caching decorator (you met it on Day 18).
@functools.lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print("fib(80):", fib(80))
print("cache info:", fib.cache_info())


# =============================================================================
# 7. DECORATORS WITH ARGUMENTS
# =============================================================================
print()
print("=" * 60)
print("7. Decorators with arguments")
print("=" * 60)


def retry(times, exceptions=(Exception,), delay=0.0):
    """Retry the function up to `times` attempts on the given exceptions."""
    def decorator(func):                       # level 2: receives the function
        @functools.wraps(func)
        def wrapper(*args, **kwargs):          # level 3: runs on each call
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as error:
                    print(f"  attempt {attempt} failed: {error}")
                    if attempt == times:
                        raise                  # out of attempts: re-raise the error
                    time.sleep(delay)          # wait a little before trying again
        return wrapper
    return decorator                           # level 1 returns the decorator


attempts = {"count": 0}


@retry(times=3, exceptions=(ConnectionError,), delay=0.01)   # retry(...) runs FIRST
def flaky_download():
    attempts["count"] += 1
    if attempts["count"] < 3:                  # fail twice, then succeed
        raise ConnectionError("network hiccup")
    return "file contents"


print("result:", flaky_download())


# =============================================================================
# 8. STACKING DECORATORS
# =============================================================================
print()
print("=" * 60)
print("8. Stacking decorators")
print("=" * 60)


def bold(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("  bold: before")
        result = f"<b>{func(*args, **kwargs)}</b>"
        print("  bold: after")
        return result
    return wrapper


def italic(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("  italic: before")
        result = f"<i>{func(*args, **kwargs)}</i>"
        print("  italic: after")
        return result
    return wrapper


@bold        # applied SECOND (outermost) -> runs FIRST
@italic      # applied FIRST (closest to def) -> runs inside bold
def text():
    return "hi"


# Same as: text = bold(italic(text))
print("result:", text())    # <b><i>hi</i></b>


# =============================================================================
# 9. CLASS-BASED DECORATORS (a sneak peek at classes - Day 31)
# =============================================================================
print()
print("=" * 60)
print("9. Class-based decorators")
print("=" * 60)

# (Classes come on Day 31 - skim this if it's new.) Any CALLABLE can be a
# decorator. A class with __call__ is handy when the decorator keeps state.


class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)   # the class version of @wraps
        self.func = func
        self.calls = 0

    def __call__(self, *args, **kwargs):       # runs whenever the object is "called"
        self.calls += 1
        return self.func(*args, **kwargs)


@CountCalls
def ping():
    return "pong"


ping()
ping()
print("ping.calls:", ping.calls, "| ping.__name__:", ping.__name__)


# =============================================================================
# 10. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("10. Pro corner")
print("=" * 60)

# PRO TIP: decorators run at DEFINITION time. This is how plugin registries
#          (Flask routes, pytest fixtures, CLI commands) work.
COMMANDS = {}


def command(name):
    def decorator(func):
        print(f"  registering {name!r} (this happens when the def runs)")
        COMMANDS[name] = func
        return func                   # return the ORIGINAL - no wrapper needed
    return decorator


@command("hello")
def hello_cmd():
    return "Hello from a command!"


@command("version")
def version_cmd():
    return "v1.0"


print("registered commands:", sorted(COMMANDS))
print("run 'hello':", COMMANDS["hello"]())

# PRO TIP: inspect.unwrap follows __wrapped__ to get the undecorated function.
print("multiply is the wrapper?          ", multiply.__wrapped__ is not multiply)          # True
print("unwrap(multiply) is the original? ", inspect.unwrap(multiply) is multiply.__wrapped__)  # True

# PRO TIP: order matters for caching + timing. cache OUTSIDE timer means a
#          cache hit never reaches the timer, so nothing is printed.
@functools.cache
@timer
def cached_square(x):
    return x * x


print("first call (timed):")
cached_square(12)
print("second call (cache hit - no timer output):")
cached_square(12)

# PRO TIP: functools.singledispatch picks an implementation by argument type.
@functools.singledispatch
def describe_value(value):
    return f"something: {value!r}"


@describe_value.register
def _(value: int):
    return f"an int: {value}"


@describe_value.register
def _(value: list):
    return f"a list of {len(value)} items"


print(describe_value(42), "|", describe_value([1, 2]), "|", describe_value(3.5))

# PRO TIP: class decorators receive a CLASS. total_ordering fills in <=, >, >=
#          from __eq__ and __lt__ (more on Day 35).
print("functools.total_ordering is a class decorator:", callable(functools.total_ordering))


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- A decorator takes a function and returns a wrapper function")
print("- @dec above def means: func = dec(func)")
print("- Wrappers use *args/**kwargs and must return the result")
print("- Always use @functools.wraps(func) on the wrapper")
print("- Decorators with arguments need one extra outer function")
print("- Stacked decorators apply bottom-up and run top-down")
print("\nNext up: Day 29 - Context Managers.")
