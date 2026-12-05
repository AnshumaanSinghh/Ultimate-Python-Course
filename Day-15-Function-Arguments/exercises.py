"""
Day 15 - Exercises
==================

How to work through this file
-----------------------------
1. Each exercise is a FUNCTION with a docstring describing what it should do.
   Some exercises also ask you to change the PARAMETER LIST (the def line).
2. Replace the line `pass  # TODO: write your code here` with your code.
3. Run the file:   python exercises.py
4. The self-check at the bottom tells you which exercises pass.
5. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Greeting with a default
# Change the def line so `greeting` is OPTIONAL with the default "Hello".
# -----------------------------------------------------------------------------
def make_greeting(name, greeting):
    """Return '<greeting>, <name>!'. The greeting defaults to 'Hello'.

    >>> make_greeting("Ana")
    'Hello, Ana!'
    >>> make_greeting("Ana", greeting="Hi")
    'Hi, Ana!'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Power with a default exponent
# Change the def line so `exponent` defaults to 2.
# -----------------------------------------------------------------------------
def power(base, exponent):
    """Return base raised to exponent. The exponent defaults to 2.

    >>> power(5)
    25
    >>> power(2, 10)
    1024
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Total of any number of values
# Change the def line so the function accepts ANY number of positional
# arguments (hint: *numbers).
# -----------------------------------------------------------------------------
def total(numbers):
    """Return the sum of all the numbers passed in. With no arguments, return 0.

    >>> total(1, 2, 3)
    6
    >>> total()
    0
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Build a profile
# Change the def line so it accepts a name plus ANY keyword arguments
# (hint: **details).
# -----------------------------------------------------------------------------
def build_profile(name):
    """Return a dict with "name" plus every extra keyword argument.

    >>> build_profile("Ana", age=28, city="Lisbon")
    {'name': 'Ana', 'age': 28, 'city': 'Lisbon'}
    >>> build_profile("Ben")
    {'name': 'Ben'}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Keyword-only options
# Change the def line so `currency` (default "USD") and `decimals` (default 2)
# are KEYWORD-ONLY parameters (hint: a bare * in the parameter list).
# -----------------------------------------------------------------------------
def format_price(amount):
    """Return the amount formatted with `decimals` decimal places + currency.

    >>> format_price(12.5)
    '12.50 USD'
    >>> format_price(3, currency="EUR", decimals=0)
    '3 EUR'

    Calling format_price(12.5, "EUR") must raise a TypeError, because
    currency can only be passed by name.
    Hint: f"{amount:.{decimals}f}" formats with a variable number of decimals.
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Fix the mutable default trap
# This function has a classic bug: calls share the same list.
# Fix the def line AND the body so every call without `cart` starts fresh.
# -----------------------------------------------------------------------------
def add_item(item, cart=[]):
    """Append `item` to `cart` and return the cart.

    If no cart is given, start a NEW empty cart every time.

    >>> add_item("apple")
    ['apple']
    >>> add_item("bread")
    ['bread']
    """
    cart.append(item)
    return cart


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Merge settings
# Change the def line so it accepts ANY number of dicts as positional
# arguments AND any keyword arguments.
# -----------------------------------------------------------------------------
def merge_settings():
    """Merge the dicts from left to right, then apply the keyword overrides.

    Later dicts win over earlier ones, and keyword arguments win over all.
    The input dicts must NOT be modified.

    >>> merge_settings({"theme": "light", "size": 12}, {"size": 14}, theme="dark")
    {'theme': 'dark', 'size': 14}
    >>> merge_settings()
    {}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Build your own partial
# -----------------------------------------------------------------------------
def partial_apply(func, *fixed_args, **fixed_kwargs):
    """Return a NEW function that calls `func` with some arguments pre-filled.

    Calling the new function with (*more_args, **more_kwargs) must call
        func(*fixed_args, *more_args, **fixed_kwargs, **more_kwargs)
    except that a keyword given at call time OVERRIDES a fixed keyword.

    Hint: you may define a function INSIDE this function and return it
    (you'll learn why this works - closures - on Day 16).

    >>> square_of_two_to = partial_apply(pow, 2)
    >>> square_of_two_to(10)            # pow(2, 10)
    1024
    >>> from_binary = partial_apply(int, base=2)
    >>> from_binary("101")              # int("101", base=2)
    5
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
    assert make_greeting("Ana", "Hi") == "Hi, Ana!", "make_greeting('Ana', 'Hi') should return 'Hi, Ana!'"
    assert make_greeting("Ana", greeting="Hey") == "Hey, Ana!", "make_greeting('Ana', greeting='Hey') should return 'Hey, Ana!'"
    assert make_greeting("Ana") == "Hello, Ana!", "make_greeting('Ana') should use the default greeting 'Hello'"


def _test_ex2():
    assert power(2, 10) == 1024, "power(2, 10) should be 1024"
    assert power(5) == 25, "power(5) should be 25 (exponent defaults to 2)"
    assert power(3, exponent=3) == 27, "power(3, exponent=3) should be 27"


def _test_ex3():
    assert total(1, 2, 3) == 6, "total(1, 2, 3) should be 6"
    assert total(10) == 10, "total(10) should be 10"
    assert total() == 0, "total() should be 0"
    assert total(*[4, 5]) == 9, "total(*[4, 5]) should be 9"


def _test_ex4():
    expected = {"name": "Ana", "age": 28, "city": "Lisbon"}
    assert build_profile("Ana", age=28, city="Lisbon") == expected, f"should return {expected}"
    assert build_profile("Ben") == {"name": "Ben"}, "build_profile('Ben') should return {'name': 'Ben'}"


def _test_ex5():
    assert format_price(12.5) == "12.50 USD", f"format_price(12.5) should be '12.50 USD', got {format_price(12.5)!r}"
    assert format_price(3, currency="EUR", decimals=0) == "3 EUR", "format_price(3, currency='EUR', decimals=0) should be '3 EUR'"
    try:
        format_price(12.5, "EUR")
    except TypeError:
        pass
    else:
        assert False, "format_price(12.5, 'EUR') should raise TypeError - make currency keyword-only with *"


def _test_ex6():
    first = add_item("apple")
    second = add_item("bread")
    assert first == ["apple"], f"the first call should return ['apple'], got {first}"
    assert second == ["bread"], f"the second call should return ['bread'] - got {second} (calls are sharing a list!)"
    my_cart = ["cheese"]
    result = add_item("wine", my_cart)
    assert result is my_cart and my_cart == ["cheese", "wine"], "passing a cart should append to THAT cart"


def _test_ex7():
    base = {"theme": "light", "size": 12}
    user = {"size": 14}
    merged = merge_settings(base, user, theme="dark")
    assert merged == {"theme": "dark", "size": 14}, f"expected {{'theme': 'dark', 'size': 14}}, got {merged}"
    assert base == {"theme": "light", "size": 12}, "the input dicts must not be modified"
    assert merge_settings() == {}, "merge_settings() should return {}"
    assert merge_settings({"a": 1}, {"b": 2}, {"a": 3}) == {"a": 3, "b": 2}, "later dicts should win"


def _test_ex8():
    two_to_the = partial_apply(pow, 2)
    assert callable(two_to_the), "partial_apply should RETURN a function"
    assert two_to_the(10) == 1024, "partial_apply(pow, 2)(10) should be 1024"
    from_binary = partial_apply(int, base=2)
    assert from_binary("101") == 5, "partial_apply(int, base=2)('101') should be 5"

    def describe(name, age, city="?"):
        return f"{name}/{age}/{city}"

    ana = partial_apply(describe, "Ana", city="Lisbon")
    assert ana(28) == "Ana/28/Lisbon", f"expected 'Ana/28/Lisbon', got {ana(28)!r}"
    assert ana(30, city="Oslo") == "Ana/30/Oslo", "a keyword given at call time should override the fixed one"


if __name__ == "__main__":
    print("Day 15 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - make_greeting with a default", _test_ex1),
        _check("Exercise 2 - power with a default exponent", _test_ex2),
        _check("Exercise 3 - total(*numbers)", _test_ex3),
        _check("Exercise 4 - build_profile(name, **details)", _test_ex4),
        _check("Exercise 5 - format_price keyword-only", _test_ex5),
        _check("Exercise 6 - fix the mutable default", _test_ex6),
        _check("Exercise 7 - merge_settings", _test_ex7),
        _check("Exercise 8 - partial_apply", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
