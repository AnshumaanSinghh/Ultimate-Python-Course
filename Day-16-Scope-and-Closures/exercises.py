"""
Day 16 - Exercises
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

TAX_RATE = 0.18   # a module-level (global) constant, used in Exercise 1


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Fix the scope bug
# -----------------------------------------------------------------------------
def add_tax(price):
    """Return the price including TAX_RATE, rounded to 2 decimal places.

    The code below calculates the right number but the caller never gets it.
    Fix it.

    >>> add_tax(100)
    118.0
    >>> add_tax(19.99)
    23.59
    """
    total = price * (1 + TAX_RATE)
    # TODO: 'total' is local - it disappears when the function ends. Fix this!


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Parameters in, return value out (no `global`)
# -----------------------------------------------------------------------------
# A beginner wrote this version, which changes a global variable:
#
#     last_ticket = 41
#     def next_ticket():
#         global last_ticket
#         last_ticket += 1
#         print("T-" + str(last_ticket))
#
# Rewrite it WITHOUT `global`: take the last number as a parameter and RETURN
# a tuple of (new_number, label). The label is "T-" followed by the number
# padded to 3 digits.
def next_ticket(last_number):
    """Return (last_number + 1, label).

    >>> next_ticket(41)
    (42, 'T-042')
    >>> next_ticket(999)
    (1000, 'T-1000')
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Make a greeter
# -----------------------------------------------------------------------------
def make_greeter(greeting):
    """Return a NEW FUNCTION that takes a name and returns '<greeting>, <name>!'.

    >>> hello = make_greeter("Hello")
    >>> hello("Ana")
    'Hello, Ana!'
    >>> make_greeter("Namaste")("Ravi")
    'Namaste, Ravi!'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Make a power function
# -----------------------------------------------------------------------------
def make_power(exponent):
    """Return a function that raises its argument to `exponent`.

    >>> square = make_power(2)
    >>> cube = make_power(3)
    >>> square(5), cube(2)
    (25, 8)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Running average
# -----------------------------------------------------------------------------
def make_averager():
    """Return a function that accepts one number at a time and returns the
    average of ALL numbers it has received so far.

    Hint: keep a running total and a count in the enclosing function and use
    `nonlocal` to update them.

    >>> avg = make_averager()
    >>> avg(10)
    10.0
    >>> avg(20)
    15.0
    >>> avg(30)
    20.0
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Bank account with a private balance
# -----------------------------------------------------------------------------
def make_account(opening_balance):
    """Return a tuple of THREE functions: (deposit, withdraw, get_balance).

    - deposit(amount)   adds amount and returns the new balance
    - withdraw(amount)  subtracts amount and returns True, but if there isn't
                        enough money it changes nothing and returns False
    - get_balance()     returns the current balance

    The balance must live ONLY inside the closure (no globals).

    >>> deposit, withdraw, get_balance = make_account(100)
    >>> deposit(50)
    150
    >>> withdraw(500)
    False
    >>> withdraw(30)
    True
    >>> get_balance()
    120
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Fix the late-binding bug
# -----------------------------------------------------------------------------
def make_adders(n):
    """Return a list of n functions. The function at index k adds k to its
    argument.

    The code below LOOKS right but every function adds n - 1. Fix it.

    >>> adders = make_adders(3)
    >>> [add(10) for add in adders]
    [10, 11, 12]
    """
    return [lambda x: x + k for k in range(n)]   # TODO: fix the bug


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A memoizing closure
# -----------------------------------------------------------------------------
def make_cached(func):
    """Return a wrapper function that behaves like func(x) but remembers
    results: calling it again with the same argument returns the stored
    result WITHOUT calling func again.

    Hint: keep a dict in the enclosing scope. (This is a hand-made version
    of functools.lru_cache, which you'll meet on Day 18.)

    >>> calls = []
    >>> def slow_square(x):
    ...     calls.append(x)
    ...     return x * x
    >>> fast_square = make_cached(slow_square)
    >>> fast_square(4), fast_square(4), fast_square(5)
    (16, 16, 25)
    >>> calls
    [4, 5]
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
    print("Day 16 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
