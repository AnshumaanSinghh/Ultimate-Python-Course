"""
Day 43 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import ast
import re


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Is it snake_case?
# -----------------------------------------------------------------------------
# A regular expression states the rule exactly:
#   [a-z_]       first character: a lowercase letter or underscore (not a digit)
#   [a-z0-9_]*   then any number of lowercase letters, digits or underscores
# fullmatch() requires the WHOLE string to match, so "" and "Total" fail.
_SNAKE_CASE = re.compile(r"[a-z_][a-z0-9_]*")


def is_snake_case(name):
    """Return True if name is a valid snake_case identifier."""
    return _SNAKE_CASE.fullmatch(name) is not None

# PRO TIP: compiling the pattern once at module level (with an UPPER_CASE or
# _private name) is a common, readable pattern for regexes used repeatedly.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Refactor: letter grades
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
    """Return the letter grade (A-F) for a score from 0 to 100.

    Raises:
        ValueError: If score is outside 0-100.
    """
    # GUARD CLAUSE: deal with invalid input first and get it out of the way.
    # Everything below can then assume the score is valid - no nesting needed.
    # (Chained comparison 0 <= score <= 100 reads like maths.)
    if not 0 <= score <= 100:
        raise ValueError(f"score must be between 0 and 100, got {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"

# PRO VERSION: data-driven - the thresholds become a table you can change
# without touching the logic:
#     GRADE_THRESHOLDS = [(90, "A"), (80, "B"), (70, "C"), (60, "D")]
#     return next((grade for limit, grade in GRADE_THRESHOLDS if score >= limit), "F")
# (or bisect.bisect for large tables).


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Find long lines
# -----------------------------------------------------------------------------
def long_lines(source, max_length=79):
    """Return the 1-based numbers of lines longer than max_length."""
    # enumerate(..., start=1) gives human-style line numbers directly.
    return [number for number, line in enumerate(source.splitlines(), start=1)
            if len(line) > max_length]


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Convert to snake_case
# -----------------------------------------------------------------------------
# Step 1: split an acronym from the next capitalised word: "HTTPResponse" -> "HTTP_Response"
# Step 2: split a lowercase letter/digit from a following capital: "getHTTP" -> "get_HTTP"
# Step 3: lowercase everything.
_ACRONYM_BOUNDARY = re.compile(r"([A-Z]+)([A-Z][a-z])")
_WORD_BOUNDARY = re.compile(r"([a-z0-9])([A-Z])")


def to_snake_case(name):
    """Convert camelCase or PascalCase to snake_case."""
    name = _ACRONYM_BOUNDARY.sub(r"\1_\2", name)    # \1 and \2 = the two captured groups
    name = _WORD_BOUNDARY.sub(r"\1_\2", name)
    return name.lower()


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A mini style checker
# -----------------------------------------------------------------------------
MAX_LINE_LENGTH = 79
_NONE_COMPARISON = re.compile(r"[=!]=\s*None\b|\bNone\s*[=!]=")


def find_style_problems(source):
    """Return sorted (line_number, code) tuples for a few PEP 8 problems."""
    problems = []
    for number, line in enumerate(source.splitlines(), start=1):
        if len(line) > MAX_LINE_LENGTH:
            problems.append((number, "E501"))
        if line.startswith("\t"):
            problems.append((number, "W191"))
        if line != line.rstrip():
            problems.append((number, "W291"))
        if _NONE_COMPARISON.search(line):
            problems.append((number, "E711"))
    return sorted(problems)       # tuples sort by line number, then by code

# PRO TIP: real linters work on TOKENS or the AST, not raw text, so they don't
# get fooled by "== None" inside a string or a comment. Exercise 7 uses ast.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Refactor with Pythonic idioms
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
    """Summarise orders: how many, total and biggest amount, and the customers."""
    amounts = [order["amount"] for order in orders]
    return {
        "count": len(orders),
        "total": round(sum(amounts), 2),
        "biggest": max(amounts, default=None),        # default handles the empty list
        "customers": sorted({order["customer"] for order in orders}),  # set = unique
    }

# NOTE: the messy version's inner loop made it O(n^2) - for every order it
# scanned the whole customer list. The set comprehension is O(n). Cleaner code
# is often faster code too.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Find missing docstrings (with ast)
# -----------------------------------------------------------------------------
_DEFINITIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def missing_docstrings(source):
    """Return public function/class names without a docstring, in source order."""
    tree = ast.parse(source)
    missing = [
        node for node in ast.walk(tree)
        if isinstance(node, _DEFINITIONS)
        and not node.name.startswith("_")
        and ast.get_docstring(node) is None
    ]
    # ast.walk visits breadth-first, not in file order - so sort by line number.
    return [node.name for node in sorted(missing, key=lambda node: node.lineno)]

# PRO TIP: this is how tools like pydocstyle (now part of ruff's "D" rules) and
# interrogate (docstring coverage) work. ast gives you the program's STRUCTURE,
# so comments and strings can't confuse it.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Cyclomatic complexity
# -----------------------------------------------------------------------------
_BRANCHES = (ast.If, ast.For, ast.While, ast.IfExp, ast.ExceptHandler)


def complexity(source, func_name):
    """Return the cyclomatic complexity of the function called func_name."""
    tree = ast.parse(source)
    function = next(
        (node for node in ast.walk(tree)
         if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == func_name),
        None,
    )
    if function is None:
        raise ValueError(f"no function named {func_name!r}")

    score = 1
    for node in ast.walk(function):           # only look INSIDE that function
        if isinstance(node, _BRANCHES):
            score += 1                        # "elif" is just a nested ast.If
        elif isinstance(node, ast.BoolOp):
            score += len(node.values) - 1     # a and b and c -> 2 extra paths
    return score

# PRO VERSION: radon (pip install radon) computes this and more:
#     radon cc -s my_module.py       -> complexity grade (A-F) per function
# and ruff's C901 rule fails CI when a function exceeds a limit (e.g. 10).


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
    print("Day 43 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
