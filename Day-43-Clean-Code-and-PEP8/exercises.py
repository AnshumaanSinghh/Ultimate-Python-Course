"""
Day 43 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace the stub with your own CLEAN code:
   good names, docstrings, small functions. Two exercises ask you to
   rewrite messy code - the self-check makes sure the behaviour is unchanged.
2. Run the file:   python exercises.py
3. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Exercises 3, 5, 7 and 8 build pieces of a real linter - the kind of tool
(ruff, flake8, pylint) that checks code for you.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import ast  # noqa: F401  (useful for Exercises 7 and 8)
import re  # noqa: F401


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Is it snake_case?
# Return True if `name` follows PEP 8's snake_case style for variables and
# functions: only lowercase letters, digits and underscores, not starting
# with a digit, and not empty.
#     "total_price", "x", "_cache", "level2"     -> True
#     "TotalPrice", "totalPrice", "total-price", "2fast", ""  -> False
# -----------------------------------------------------------------------------
def is_snake_case(name):
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Refactor: letter grades
# The function below works, but it's a mess. Write letter_grade(score) that
# returns EXACTLY the same results, written cleanly:
#   - raise ValueError for scores below 0 or above 100 (guard clause first!)
#   - then a flat if/elif chain (no nesting) for A (90+), B (80+), C (70+),
#     D (60+) and F
#   - give it a docstring
# -----------------------------------------------------------------------------
def g(s):
    if s >= 0:
        if s <= 100:
            if s >= 90:
                return "A"
            else:
                if s >= 80:
                    return "B"
                else:
                    if s >= 70:
                        return "C"
                    else:
                        if s >= 60:
                            return "D"
                        else:
                            return "F"
        else:
            raise ValueError("bad")
    else:
        raise ValueError("bad")


def letter_grade(score):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Find long lines
# Given source code as ONE string, return the line numbers (starting at 1) of
# lines longer than max_length characters.
#     long_lines("short\n" + "x" * 90 + "\nok", max_length=79) -> [2]
# -----------------------------------------------------------------------------
def long_lines(source, max_length=79):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Convert to snake_case
# Convert camelCase and PascalCase names to snake_case. Treat runs of capitals
# (acronyms) as one word.
#     "totalPrice"       -> "total_price"
#     "ShoppingCart"     -> "shopping_cart"
#     "getHTTPResponse"  -> "get_http_response"
#     "already_snake"    -> "already_snake"
# Hint: two regex substitutions with re.sub() - one for "lower/digit followed
# by Upper", one for "an acronym followed by a capitalised word".
# -----------------------------------------------------------------------------
def to_snake_case(name):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A mini style checker
# Return a list of (line_number, code) tuples for these problems, sorted by
# line number (and by code when one line has several problems):
#     "E501"  line longer than 79 characters
#     "W191"  line starts with a tab
#     "W291"  line ends with spaces or tabs (trailing whitespace)
#     "E711"  comparison to None using == or != (should be "is" / "is not")
#     find_style_problems("x = 1 \nif y == None:\n\tpass")
#         -> [(1, "W291"), (2, "E711"), (3, "W191")]
# -----------------------------------------------------------------------------
def find_style_problems(source):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Refactor with Pythonic idioms
# _messy_summary() below works but is written like another language. Write
# summarize_orders(orders) returning the SAME dict, using Pythonic tools
# (len, sum, max with default, sorted, set comprehension...).
# Each order is a dict like {"customer": "ana", "amount": 12.5}.
# -----------------------------------------------------------------------------
def _messy_summary(orders):
    count = 0
    total = 0
    biggest = None
    customers = []
    for i in range(len(orders)):
        count = count + 1
        total = total + orders[i]["amount"]
        if biggest == None or orders[i]["amount"] > biggest:  # noqa: E711
            biggest = orders[i]["amount"]
        found = False
        for j in range(len(customers)):
            if customers[j] == orders[i]["customer"]:
                found = True
        if found == False:  # noqa: E712
            customers.append(orders[i]["customer"])
    customers.sort()
    return {"count": count, "total": round(total, 2), "biggest": biggest, "customers": customers}


def summarize_orders(orders):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Find missing docstrings (with ast)
# Return the names of PUBLIC functions and classes (names not starting with
# "_") that have no docstring - anywhere in the source, including methods -
# in the order they appear.
# Hints: ast.parse(source), ast.walk(tree), isinstance(node, (ast.FunctionDef,
# ast.AsyncFunctionDef, ast.ClassDef)), ast.get_docstring(node), node.lineno
# -----------------------------------------------------------------------------
def missing_docstrings(source):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Cyclomatic complexity
# Find the function called func_name in `source` and return its complexity:
#     1
#     + 1 for every if/elif, for, while, conditional expression (x if c else y)
#       and except handler        (ast.If, ast.For, ast.While, ast.IfExp, ast.ExceptHandler)
#     + (number of operands - 1) for every "and"/"or" chain  (ast.BoolOp)
# Raise ValueError if there is no function with that name.
#     complexity("def f(x):\n    return x", "f") -> 1
# -----------------------------------------------------------------------------
def complexity(source, func_name):
    pass  # TODO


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


def _raises_value_error(func, *args):
    try:
        func(*args)
    except ValueError:
        return True
    return False


def _test_ex1():
    for name in ("total_price", "x", "_cache", "level2"):
        assert is_snake_case(name) is True, f"{name!r} is snake_case"
    for name in ("TotalPrice", "totalPrice", "total-price", "2fast", ""):
        assert is_snake_case(name) is False, f"{name!r} is NOT snake_case"


def _test_ex2():
    for score in range(0, 101):
        assert letter_grade(score) == g(score), f"letter_grade({score}) should be {g(score)!r}"
    assert letter_grade(89.5) == "B", "letter_grade(89.5) should be 'B'"
    assert _raises_value_error(letter_grade, -1) and _raises_value_error(letter_grade, 101), \
        "scores outside 0-100 should raise ValueError"
    assert letter_grade.__doc__, "give letter_grade a docstring"


def _test_ex3():
    source = "short\n" + "x" * 90 + "\nok\n" + "y" * 80
    assert long_lines(source) == [2, 4], f"expected [2, 4], got {long_lines(source)}"
    assert long_lines(source, max_length=85) == [2], "max_length should be respected"
    assert long_lines("") == [], "empty source -> []"


def _test_ex4():
    cases = {"totalPrice": "total_price", "ShoppingCart": "shopping_cart",
             "getHTTPResponse": "get_http_response", "already_snake": "already_snake",
             "parseJSON": "parse_json", "version2Update": "version2_update"}
    for name, expected in cases.items():
        assert to_snake_case(name) == expected, f"to_snake_case({name!r}) should be {expected!r}, got {to_snake_case(name)!r}"


def _test_ex5():
    source = "x = 1 \nif y == None:\n\tpass\nok = z != None\n" + "a" * 80 + "  "
    expected = [(1, "W291"), (2, "E711"), (3, "W191"), (4, "E711"), (5, "E501"), (5, "W291")]
    result = find_style_problems(source)
    assert result == expected, f"expected {expected}, got {result}"
    assert find_style_problems("if x is None:\n    pass") == [], "clean code -> []"


def _test_ex6():
    samples = [
        [{"customer": "ben", "amount": 12.5}, {"customer": "ana", "amount": 40.0}, {"customer": "ben", "amount": 7.25}],
        [{"customer": "cy", "amount": 3.0}],
        [],
    ]
    for orders in samples:
        expected = _messy_summary(orders)
        result = summarize_orders(orders)
        assert result == expected, f"for {len(orders)} order(s) expected {expected}, got {result}"


def _test_ex7():
    source = '''
def documented():
    """I have a docstring."""

def undocumented():
    pass

def _private():
    pass

class Shape:
    """A shape."""

    def area(self):
        return 0

    def perimeter(self):
        """Return the perimeter."""

class Point:
    pass
'''
    result = missing_docstrings(source)
    assert result == ["undocumented", "area", "Point"], f"expected ['undocumented', 'area', 'Point'], got {result}"


def _test_ex8():
    simple = "def f(x):\n    return x"
    branches = "def g(x):\n    if x > 0:\n        return 1\n    elif x < 0:\n        return -1\n    return 0"
    busy = ("def h(xs):\n    for x in xs:\n        if x and x > 2 or x < -2:\n            print(x)\n"
            "    while False:\n        pass\n    try:\n        pass\n    except ValueError:\n        pass\n"
            "    except KeyError:\n        pass\n    return 1 if xs else 0")
    assert complexity(simple, "f") == 1, "a function with no branches has complexity 1"
    assert complexity(branches, "g") == 3, "if + elif -> 3"
    # 1 + for + if + or + and + while + 2 excepts + conditional expression = 9
    assert complexity(busy, "h") == 9, f"expected 9 for h, got {complexity(busy, 'h')}"
    assert complexity(simple + "\n\n" + branches, "g") == 3, "only count the named function"
    assert _raises_value_error(complexity, simple, "missing"), "an unknown function name should raise ValueError"


if __name__ == "__main__":
    print("Day 43 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Is it snake_case?", _test_ex1),
        _check("Exercise 2 - Refactor: letter grades", _test_ex2),
        _check("Exercise 3 - Find long lines", _test_ex3),
        _check("Exercise 4 - Convert to snake_case", _test_ex4),
        _check("Exercise 5 - A mini style checker", _test_ex5),
        _check("Exercise 6 - Refactor with Pythonic idioms", _test_ex6),
        _check("Exercise 7 - Find missing docstrings", _test_ex7),
        _check("Exercise 8 - Cyclomatic complexity", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
