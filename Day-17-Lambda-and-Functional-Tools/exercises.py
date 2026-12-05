"""
Day 17 - Exercises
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

from functools import reduce   # you'll need this for Exercises 5 and 8


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Sort words by length
# -----------------------------------------------------------------------------
def sort_by_length(words):
    """Return a NEW list of the words sorted from shortest to longest.
    Words of equal length keep their original order. Don't change `words`.

    >>> sort_by_length(["pear", "fig", "banana", "kiwi"])
    ['fig', 'pear', 'kiwi', 'banana']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Celsius to Fahrenheit with map
# -----------------------------------------------------------------------------
def celsius_to_fahrenheit(temps):
    """Use map() to convert every Celsius value to Fahrenheit and return a list.
    Formula: F = C * 9 / 5 + 32

    >>> celsius_to_fahrenheit([0, 100, -40])
    [32.0, 212.0, -40.0]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Keep the even numbers with filter
# -----------------------------------------------------------------------------
def keep_evens(numbers):
    """Use filter() to return a list of only the even numbers, in order.

    >>> keep_evens([1, 2, 3, 4, 10, 11])
    [2, 4, 10]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Top student
# -----------------------------------------------------------------------------
def top_student(records):
    """`records` is a list of (name, score) tuples. Return the NAME of the
    student with the highest score. If two students tie, return the one that
    appears first. Return None for an empty list.

    Hint: max() with a key, then pick the name out of the tuple.

    >>> top_student([("Ana", 88), ("Ben", 95), ("Cy", 95)])
    'Ben'
    >>> top_student([]) is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Product of a list with reduce
# -----------------------------------------------------------------------------
def product(numbers):
    """Use functools.reduce to multiply all the numbers together.
    The product of an empty list is 1.

    >>> product([2, 3, 4])
    24
    >>> product([])
    1
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Validate passwords with any / all
# -----------------------------------------------------------------------------
def is_strong_password(password):
    """Return True only if ALL of these are true:
    - at least 8 characters long
    - contains at least one digit
    - contains at least one uppercase letter
    - contains at least one lowercase letter
    - contains NO spaces

    Hint: any(ch.isdigit() for ch in password) checks "at least one digit".

    >>> is_strong_password("Secret123")
    True
    >>> is_strong_password("secret123")
    False
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Leaderboard: multi-key sort
# -----------------------------------------------------------------------------
def leaderboard(players):
    """`players` is a list of dicts like {"name": "ana", "points": 30, "wins": 2}.
    Return a list of NAMES ordered by:
      1. points, highest first
      2. then wins, highest first
      3. then name alphabetically, ignoring upper/lower case

    Do it with a single sorted() call and a key that returns a tuple.

    >>> leaderboard([
    ...     {"name": "cy", "points": 30, "wins": 1},
    ...     {"name": "Ben", "points": 30, "wins": 3},
    ...     {"name": "ana", "points": 50, "wins": 0},
    ...     {"name": "Dee", "points": 30, "wins": 1},
    ... ])
    ['ana', 'Ben', 'cy', 'Dee']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Compose functions into a pipeline
# -----------------------------------------------------------------------------
def compose(*funcs):
    """Return ONE function that passes its argument through every function in
    `funcs`, from LEFT to RIGHT.

    compose(f, g, h)(x) == h(g(f(x)))
    compose() with no functions returns its argument unchanged.

    Hint: reduce over funcs, starting from the argument.

    >>> clean = compose(str.strip, str.lower, lambda s: s.replace(" ", "-"))
    >>> clean("  Hello World  ")
    'hello-world'
    >>> compose()(42)
    42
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
    print("Day 17 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
