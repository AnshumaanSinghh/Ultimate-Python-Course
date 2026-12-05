"""
Day 15 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Greeting with a default
# -----------------------------------------------------------------------------
def make_greeting(name, greeting="Hello"):
    """Return '<greeting>, <name>!'. The greeting defaults to 'Hello'."""
    # `greeting="Hello"` in the def line makes the parameter optional.
    return f"{greeting}, {name}!"


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Power with a default exponent
# -----------------------------------------------------------------------------
def power(base, exponent=2):
    """Return base raised to exponent. The exponent defaults to 2."""
    return base ** exponent

    # NOTE: the required parameter (base) comes BEFORE the optional one.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Total of any number of values
# -----------------------------------------------------------------------------
def total(*numbers):
    """Return the sum of all the numbers passed in (0 if none)."""
    # *numbers packs every positional argument into a tuple: total(1, 2) -> (1, 2).
    # sum() of an empty tuple is 0, so total() works with no special case.
    return sum(numbers)


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Build a profile
# -----------------------------------------------------------------------------
def build_profile(name, **details):
    """Return a dict with "name" plus every extra keyword argument."""
    # **details packs extra keyword arguments into a dict: age=28 -> {"age": 28}.
    profile = {"name": name}
    profile.update(details)
    return profile

    # PRO VERSION: one expression with dict unpacking:
    #     return {"name": name, **details}


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Keyword-only options
# -----------------------------------------------------------------------------
def format_price(amount, *, currency="USD", decimals=2):
    """Return the amount formatted with `decimals` decimal places + currency."""
    # Everything after the bare * must be passed by NAME, so
    # format_price(12.5, "EUR") is rejected with a TypeError.
    # A nested {decimals} inside the format spec makes the precision dynamic.
    return f"{amount:.{decimals}f} {currency}"


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Fix the mutable default trap
# -----------------------------------------------------------------------------
def add_item(item, cart=None):
    """Append `item` to `cart` and return the cart (a NEW cart if none given)."""
    # The original default [] was created ONCE, when `def` ran, and then
    # shared by every call. None is immutable, so it's a safe default:
    # we create a brand-new list inside the function, on each call.
    if cart is None:          # `is` - there is only ever one None object
        cart = []
    cart.append(item)
    return cart

    # GOTCHA: `cart = cart or []` looks shorter but is subtly wrong: if the
    #         caller passes their own EMPTY list, it's falsy, so we'd replace
    #         it with a new one and the caller's list would never be updated.


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Merge settings
# -----------------------------------------------------------------------------
def merge_settings(*dicts, **overrides):
    """Merge dicts left to right, then apply keyword overrides (inputs untouched)."""
    merged = {}                   # a NEW dict, so the inputs are never modified
    for settings in dicts:        # dicts is a tuple of every positional argument
        merged.update(settings)   # later dicts overwrite earlier keys
    merged.update(overrides)      # keyword arguments win over everything
    return merged

    # PRO VERSION (Python 3.9+ dict union):
    #     merged = {}
    #     for settings in dicts:
    #         merged |= settings
    #     return merged | overrides
    # GOTCHA: starting from dicts[0] and updating it would MODIFY the caller's
    #         first dict - always merge into a fresh one.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Build your own partial
# -----------------------------------------------------------------------------
def partial_apply(func, *fixed_args, **fixed_kwargs):
    """Return a new function that calls `func` with some arguments pre-filled."""

    def wrapper(*more_args, **more_kwargs):
        # Combine keyword arguments: the right-hand dict wins on clashes, so
        # call-time keywords override the fixed ones.
        all_kwargs = {**fixed_kwargs, **more_kwargs}
        # Fixed positional arguments go first, then the new ones.
        return func(*fixed_args, *more_args, **all_kwargs)

    return wrapper   # return the function itself - no () - so it can be called later

    # WHY it works: `wrapper` remembers func, fixed_args and fixed_kwargs even
    # after partial_apply has returned. That memory is called a CLOSURE -
    # it's tomorrow's topic (Day 16).
    # PRO VERSION: the standard library already has this, implemented in C,
    # with nice introspection (.func, .args, .keywords):
    #     from functools import partial
    #     from_binary = partial(int, base=2)
    # NOTE: `func(*a, **kw1, **kw2)` with a key in BOTH dicts raises TypeError
    #       ("got multiple values for keyword argument") - that's why we merge
    #       the dicts first instead of unpacking both into the call.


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
    print("Day 15 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
