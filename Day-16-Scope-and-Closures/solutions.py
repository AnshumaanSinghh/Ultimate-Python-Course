"""
Day 16 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

TAX_RATE = 0.18


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Fix the scope bug
# -----------------------------------------------------------------------------
def add_tax(price):
    """Return the price including TAX_RATE, rounded to 2 decimal places."""
    # Reading the global TAX_RATE is fine - we never ASSIGN to it, so LEGB
    # finds it in the Global scope.
    total = price * (1 + TAX_RATE)
    # 'total' is local and dies when the function ends. `return` hands the
    # value back to the caller before that happens.
    return round(total, 2)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Parameters in, return value out
# -----------------------------------------------------------------------------
def next_ticket(last_number):
    """Return (last_number + 1, label)."""
    new_number = last_number + 1
    # :03d pads with zeros to at least 3 digits; bigger numbers just grow.
    label = f"T-{new_number:03d}"
    return new_number, label   # a tuple - the caller can unpack it

# WHY this is better than the `global` version: the function no longer has a
# hidden dependency, so you can test it with any number, run several ticket
# queues side by side, and it never surprises other code by changing state.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Make a greeter
# -----------------------------------------------------------------------------
def make_greeter(greeting):
    """Return a function that greets a name with `greeting`."""
    def greet(name):
        # 'greeting' isn't local to greet - LEGB finds it in the Enclosing
        # scope (make_greeter), and the closure keeps it alive.
        return f"{greeting}, {name}!"

    return greet   # the function object itself, NOT greet(...)


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Make a power function
# -----------------------------------------------------------------------------
def make_power(exponent):
    """Return a function that raises its argument to `exponent`."""
    def power(base):
        return base ** exponent

    return power

# PRO VERSION: a lambda (Day 17) is fine for a one-expression closure:
#     def make_power(exponent):
#         return lambda base: base ** exponent
# The built-in pow() plus functools.partial also works, but partial can only
# fix arguments from the LEFT, so pow's (base, exp) order makes it awkward.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Running average
# -----------------------------------------------------------------------------
def make_averager():
    """Return a function that returns the running average of all inputs."""
    total = 0
    count = 0

    def add(number):
        # We REASSIGN total and count, so without nonlocal Python would treat
        # them as locals of add() and raise UnboundLocalError.
        nonlocal total, count
        total += number
        count += 1
        return total / count   # / always returns a float

    return add

# PRO VERSION: storing every number in a list also works and needs no
# `nonlocal` (we MUTATE the list instead of reassigning a name):
#     def make_averager():
#         numbers = []
#         def add(number):
#             numbers.append(number)
#             return sum(numbers) / len(numbers)
#         return add
# ...but it uses O(n) memory and O(n) time per call. The total/count version
# is O(1) for both - a nice example of choosing the right state.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Bank account with a private balance
# -----------------------------------------------------------------------------
def make_account(opening_balance):
    """Return (deposit, withdraw, get_balance) sharing one private balance."""
    balance = opening_balance

    def deposit(amount):
        nonlocal balance
        balance += amount
        return balance

    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return False        # refuse - and leave balance untouched
        balance -= amount
        return True

    def get_balance():
        # Only READS balance, so no nonlocal needed.
        return balance

    # All three closures share the SAME cell for `balance`.
    return deposit, withdraw, get_balance

# PRO TIP: three functions sharing state is exactly what an object is. On
# Day 31 you'll write this as `class Account` with methods - clearer once the
# number of operations grows. Closures shine for ONE function plus state.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Fix the late-binding bug
# -----------------------------------------------------------------------------
def make_adders(n):
    """Return n functions; the one at index k adds k."""
    # BUG: `lambda x: x + k` looks up k when the lambda is CALLED. By then the
    # comprehension has finished and k == n - 1 for every lambda.
    # FIX: a default argument is evaluated when the lambda is DEFINED, so each
    # lambda gets its own k.
    return [lambda x, k=k: x + k for k in range(n)]

# PRO VERSION: functools.partial binds immediately and can't be accidentally
# overridden by a caller passing a second argument:
#     from functools import partial
#     from operator import add
#     return [partial(add, k) for k in range(n)]
# Or use a factory function, which creates a fresh scope per value:
#     def make_adder(k):
#         return lambda x: x + k
#     return [make_adder(k) for k in range(n)]


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A memoizing closure
# -----------------------------------------------------------------------------
def make_cached(func):
    """Return a wrapper that caches func's results by argument."""
    cache = {}   # lives in the enclosing scope, shared by every call

    def wrapper(x):
        # We only MUTATE the dict (cache[x] = ...), never reassign `cache`,
        # so `nonlocal` isn't needed here.
        if x not in cache:
            cache[x] = func(x)
        return cache[x]

    return wrapper

# PRO TIP: `if x not in cache` + `cache[x]` does two lookups. A sentinel
# avoids that and also handles functions that legitimately return None:
#     _missing = object()
#     result = cache.get(x, _missing)
#     if result is _missing:
#         result = cache[x] = func(x)
#     return result
# This is essentially how functools.cache works (it's written in C and
# supports many arguments). Note the cache grows forever - lru_cache(maxsize=N)
# bounds it. Arguments must be hashable to be dict keys.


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
    assert add_tax(100) == 118.0, f"add_tax(100) should return 118.0, got {add_tax(100)!r}"
    assert add_tax(19.99) == 23.59, f"add_tax(19.99) should return 23.59, got {add_tax(19.99)!r}"


def _test_ex2():
    assert next_ticket(41) == (42, "T-042"), f"next_ticket(41) should be (42, 'T-042'), got {next_ticket(41)!r}"
    assert next_ticket(0) == (1, "T-001"), f"next_ticket(0) should be (1, 'T-001'), got {next_ticket(0)!r}"
    assert next_ticket(999) == (1000, "T-1000"), "next_ticket(999) should be (1000, 'T-1000')"


def _test_ex3():
    hello = make_greeter("Hello")
    assert callable(hello), "make_greeter should RETURN a function (no parentheses after its name)"
    assert hello("Ana") == "Hello, Ana!", f"expected 'Hello, Ana!', got {hello('Ana')!r}"
    assert make_greeter("Namaste")("Ravi") == "Namaste, Ravi!", "expected 'Namaste, Ravi!'"


def _test_ex4():
    square, cube = make_power(2), make_power(3)
    assert callable(square), "make_power should RETURN a function"
    assert square(5) == 25, f"square(5) should be 25, got {square(5)!r}"
    assert cube(2) == 8, f"cube(2) should be 8, got {cube(2)!r}"
    assert make_power(0)(7) == 1, "anything to the power 0 is 1"


def _test_ex5():
    avg = make_averager()
    assert callable(avg), "make_averager should RETURN a function"
    got = [avg(10), avg(20), avg(30)]
    assert got == [10.0, 15.0, 20.0], f"expected [10.0, 15.0, 20.0], got {got}"
    other = make_averager()
    assert other(4) == 4.0, "each averager must keep its OWN total and count"


def _test_ex6():
    result = make_account(100)
    assert isinstance(result, tuple) and len(result) == 3, "return a tuple of 3 functions"
    deposit, withdraw, get_balance = result
    assert deposit(50) == 150, "deposit(50) on 100 should return 150"
    assert withdraw(500) is False, "withdrawing too much should return False"
    assert get_balance() == 150, "a failed withdrawal must not change the balance"
    assert withdraw(30) is True, "withdraw(30) should succeed and return True"
    assert get_balance() == 120, f"balance should be 120, got {get_balance()!r}"
    _, _, other_balance = make_account(5)
    assert other_balance() == 5, "each account must have its own balance"


def _test_ex7():
    adders = make_adders(3)
    got = [add(10) for add in adders]
    assert got == [10, 11, 12], f"expected [10, 11, 12], got {got} (late binding!)"


def _test_ex8():
    calls = []

    def slow_square(x):
        calls.append(x)
        return x * x

    fast_square = make_cached(slow_square)
    assert callable(fast_square), "make_cached should RETURN a function"
    got = (fast_square(4), fast_square(4), fast_square(5))
    assert got == (16, 16, 25), f"expected (16, 16, 25), got {got}"
    assert calls == [4, 5], f"slow_square should run once per new argument, calls were {calls}"


if __name__ == "__main__":
    print("Day 16 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Fix the scope bug", _test_ex1),
        _check("Exercise 2 - Parameters in, return out", _test_ex2),
        _check("Exercise 3 - Make a greeter", _test_ex3),
        _check("Exercise 4 - Make a power function", _test_ex4),
        _check("Exercise 5 - Running average", _test_ex5),
        _check("Exercise 6 - Bank account", _test_ex6),
        _check("Exercise 7 - Fix the late-binding bug", _test_ex7),
        _check("Exercise 8 - A memoizing closure", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
