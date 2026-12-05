"""
Day 17 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

from functools import reduce


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Sort words by length
# -----------------------------------------------------------------------------
def sort_by_length(words):
    """Return a new list sorted shortest to longest (stable for ties)."""
    # sorted() always returns a NEW list, so the original is untouched.
    # key=len means "compare len(word)", and Python's sort is STABLE, so
    # "pear" stays ahead of "kiwi" (both length 4) because it came first.
    return sorted(words, key=len)

# GOTCHA: words.sort(key=len) would modify the caller's list AND return None.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Celsius to Fahrenheit with map
# -----------------------------------------------------------------------------
def celsius_to_fahrenheit(temps):
    """Convert each Celsius value to Fahrenheit using map()."""
    # map returns a lazy iterator; list() runs it and collects the results.
    return list(map(lambda c: c * 9 / 5 + 32, temps))

# PRO VERSION: a comprehension is arguably clearer when you need a lambda:
#     return [c * 9 / 5 + 32 for c in temps]


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Keep the even numbers with filter
# -----------------------------------------------------------------------------
def keep_evens(numbers):
    """Return only the even numbers, using filter()."""
    # filter keeps items where the function returns something truthy.
    return list(filter(lambda n: n % 2 == 0, numbers))

# PRO VERSION: [n for n in numbers if n % 2 == 0]
# GOTCHA: filter(lambda n: n % 2, numbers) keeps the ODD numbers, because
#         n % 2 is 1 (truthy) for odd numbers and 0 (falsy) for even ones.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Top student
# -----------------------------------------------------------------------------
def top_student(records):
    """Return the name with the highest score (first one wins ties)."""
    if not records:          # an empty list is falsy
        return None
    # max() compares the KEY (the score) but returns the whole tuple.
    # When several items share the max key, max() returns the FIRST one.
    best = max(records, key=lambda record: record[1])
    return best[0]

# PRO VERSION: max() has a `default` for empty input, and operator.itemgetter
# is a fast, readable key:
#     from operator import itemgetter
#     best = max(records, key=itemgetter(1), default=None)
#     return best[0] if best else None


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Product of a list with reduce
# -----------------------------------------------------------------------------
def product(numbers):
    """Multiply all numbers together; the empty product is 1."""
    # The third argument (1) is the starting accumulator. It makes the empty
    # list work AND is the "identity" for multiplication (x * 1 == x).
    return reduce(lambda acc, n: acc * n, numbers, 1)

# PRO VERSION: math.prod(numbers) does exactly this, in C.
# Or with the operator module: reduce(operator.mul, numbers, 1)


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Validate passwords with any / all
# -----------------------------------------------------------------------------
def is_strong_password(password):
    """Check length, digit, upper, lower and no spaces."""
    rules = [
        len(password) >= 8,
        any(ch.isdigit() for ch in password),   # at least one digit
        any(ch.isupper() for ch in password),   # at least one uppercase
        any(ch.islower() for ch in password),   # at least one lowercase
        not any(ch.isspace() for ch in password),  # no whitespace at all
    ]
    # all() is True only if every rule is True.
    return all(rules)

# PRO TIP: the list above evaluates EVERY rule. To short-circuit (stop at the
# first failure), chain with `and` instead, or put lambdas in the list and
# call them lazily inside all():
#     checks = [lambda: len(password) >= 8, lambda: ...]
#     return all(check() for check in checks)
# For real systems, also check against lists of breached passwords - length
# beats complexity rules (see NIST SP 800-63B).


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Leaderboard: multi-key sort
# -----------------------------------------------------------------------------
def leaderboard(players):
    """Order names by points desc, wins desc, then name (case-insensitive)."""
    # Tuples compare element by element. Negating the numbers turns
    # "highest first" into the normal ascending order, so ONE sort with
    # ONE key handles all three rules.
    ranked = sorted(
        players,
        key=lambda p: (-p["points"], -p["wins"], p["name"].lower()),
    )
    return [p["name"] for p in ranked]

# PRO VERSION: negation only works for numbers. For mixed directions on
# strings, use STABLE multi-pass sorting - sort by the least important key
# first, then by more important keys:
#     ranked = sorted(players, key=lambda p: p["name"].lower())
#     ranked.sort(key=lambda p: (p["points"], p["wins"]), reverse=True)
# reverse=True keeps stability for equal items, so name order survives.
# PRO TIP: str.casefold() is a stronger lower() for international text
# ("Straße".casefold() == "strasse").


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Compose functions into a pipeline
# -----------------------------------------------------------------------------
def compose(*funcs):
    """Return a function applying funcs left to right."""
    def pipeline(value):
        # reduce starts with `value`, then applies each function to the
        # running result: f1(value) -> f2(that) -> f3(that) ...
        # With no funcs, reduce just returns the initial value unchanged.
        return reduce(lambda acc, func: func(acc), funcs, value)

    return pipeline

# WHY a closure: `funcs` is captured once when compose() runs; the returned
# pipeline can be reused many times.
# PRO VERSION (plain loop - often the most readable choice):
#     def pipeline(value):
#         for func in funcs:
#             value = func(value)
#         return value
# Composition is the heart of functional programming; libraries like toolz
# offer compose/pipe helpers built on exactly this idea.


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
    words = ["pear", "fig", "banana", "kiwi"]
    got = sort_by_length(words)
    assert got == ["fig", "pear", "kiwi", "banana"], f"expected ['fig', 'pear', 'kiwi', 'banana'], got {got}"
    assert words == ["pear", "fig", "banana", "kiwi"], "don't change the original list - return a new one"


def _test_ex2():
    got = celsius_to_fahrenheit([0, 100, -40, 37])
    assert isinstance(got, list), f"return a list (wrap map in list()), got {type(got).__name__}"
    assert got == [32.0, 212.0, -40.0, 98.6], f"expected [32.0, 212.0, -40.0, 98.6], got {got}"


def _test_ex3():
    got = keep_evens([1, 2, 3, 4, 10, 11])
    assert got == [2, 4, 10], f"expected [2, 4, 10], got {got}"
    assert keep_evens([]) == [], "an empty list should give an empty list"


def _test_ex4():
    got = top_student([("Ana", 88), ("Ben", 95), ("Cy", 95)])
    assert got == "Ben", f"expected 'Ben' (first of the tied top scores), got {got!r}"
    assert top_student([("Solo", 1)]) == "Solo", "a single student is the top student"
    assert top_student([]) is None, "an empty list should return None"


def _test_ex5():
    assert product([2, 3, 4]) == 24, f"product([2, 3, 4]) should be 24, got {product([2, 3, 4])!r}"
    assert product([]) == 1, f"product([]) should be 1, got {product([])!r}"
    assert product([5]) == 5, "product([5]) should be 5"


def _test_ex6():
    cases = {
        "Secret123": True,
        "secret123": False,   # no uppercase
        "SECRET123": False,   # no lowercase
        "SecretPass": False,  # no digit
        "Se1": False,         # too short
        "Secret 123": False,  # contains a space
    }
    for password, expected in cases.items():
        got = is_strong_password(password)
        assert got is expected, f"is_strong_password({password!r}) should be {expected}, got {got!r}"


def _test_ex7():
    players = [
        {"name": "cy", "points": 30, "wins": 1},
        {"name": "Ben", "points": 30, "wins": 3},
        {"name": "ana", "points": 50, "wins": 0},
        {"name": "Dee", "points": 30, "wins": 1},
    ]
    got = leaderboard(players)
    assert got == ["ana", "Ben", "cy", "Dee"], f"expected ['ana', 'Ben', 'cy', 'Dee'], got {got}"


def _test_ex8():
    clean = compose(str.strip, str.lower, lambda s: s.replace(" ", "-"))
    assert callable(clean), "compose should RETURN a function"
    assert clean("  Hello World  ") == "hello-world", f"expected 'hello-world', got {clean('  Hello World  ')!r}"
    add_then_double = compose(lambda x: x + 1, lambda x: x * 2)
    assert add_then_double(3) == 8, "functions must run LEFT to RIGHT: (3 + 1) * 2 = 8"
    assert compose()(42) == 42, "compose() with no functions should return the argument unchanged"


if __name__ == "__main__":
    print("Day 17 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Sort words by length", _test_ex1),
        _check("Exercise 2 - Celsius to Fahrenheit", _test_ex2),
        _check("Exercise 3 - Keep the even numbers", _test_ex3),
        _check("Exercise 4 - Top student", _test_ex4),
        _check("Exercise 5 - Product with reduce", _test_ex5),
        _check("Exercise 6 - Strong password", _test_ex6),
        _check("Exercise 7 - Leaderboard", _test_ex7),
        _check("Exercise 8 - Compose functions", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
