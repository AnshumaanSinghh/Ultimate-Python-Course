"""
Day 19 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

You decide which imports to write! Add them at the top of this file (the
PEP 8 way) or inside the functions.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# Write your imports here 👇


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Circle area with math
# -----------------------------------------------------------------------------
def circle_area(radius):
    """Return the area of a circle (pi * r squared), rounded to 2 decimals.
    Use math.pi - don't type 3.14!

    >>> circle_area(1)
    3.14
    >>> circle_area(2.5)
    19.63
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Score summary with statistics
# -----------------------------------------------------------------------------
def score_summary(scores):
    """Return a tuple (mean, median) of the scores using the `statistics`
    module (import it with the alias `stats` for practice).

    >>> score_summary([70, 80, 90, 100])
    (85, 85.0)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - File extension with os.path
# -----------------------------------------------------------------------------
def get_extension(filename):
    """Return the file's extension in lowercase, including the dot, or ''
    if it has none. Use os.path.splitext.

    >>> get_extension("Report.PDF")
    '.pdf'
    >>> get_extension("archive.tar.gz")
    '.gz'
    >>> get_extension("README")
    ''
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Ring area using the local toolkit package
# -----------------------------------------------------------------------------
def ring_area(outer_radius, inner_radius):
    """Return the area of a ring (a big circle minus a small one), rounded to
    2 decimals. Use circle_area from the `toolkit` package in this folder:

        from toolkit.geometry import circle_area as toolkit_circle_area

    (We rename it so it doesn't clash with YOUR circle_area from Exercise 1!)

    >>> ring_area(5, 3)
    50.27
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Load a function by name with importlib
# -----------------------------------------------------------------------------
def load_function(module_name, function_name):
    """Import the module called `module_name` and return its attribute
    called `function_name`. Both arguments are STRINGS.

    Hint: importlib.import_module() and the built-in getattr().

    >>> sqrt = load_function("math", "sqrt")
    >>> sqrt(16)
    4.0
    >>> load_function("toolkit.text", "slugify")("Hi There")
    'hi-there'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Which modules are available?
# -----------------------------------------------------------------------------
def available_modules(names):
    """Return a dict mapping each module name to True if it can be imported
    and False if not - WITHOUT actually importing it.

    Hint: importlib.util.find_spec(name) returns None for missing modules.
    (You need `import importlib.util` - importing just `importlib` isn't
    guaranteed to load its `util` submodule.)

    >>> available_modules(["json", "not_a_real_module_123"])
    {'json': True, 'not_a_real_module_123': False}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A module's public API
# -----------------------------------------------------------------------------
def public_api(module):
    """Return a SORTED list of the module's public names:
    - if the module defines __all__, return sorted(__all__)
    - otherwise, every name in dir(module) that does NOT start with "_"
      and is NOT itself a module (e.g. skip `math` inside a module that did
      `import math`). Hint: inspect.ismodule() or isinstance(x, types.ModuleType).

    >>> import greetings
    >>> public_api(greetings)
    ['DEFAULT_GREETING', 'farewell', 'greet']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - What kind of module is it?
# -----------------------------------------------------------------------------
def module_kind(name):
    """Describe a module WITHOUT importing it. Return one of:
    - "missing"   if it can't be found
    - "built-in"  if its spec's origin is "built-in" (compiled into Python)
    - "package"   if it's a package (its spec has submodule_search_locations)
    - "module"    otherwise

    Hint: importlib.util.find_spec(name).

    >>> module_kind("sys")
    'built-in'
    >>> module_kind("json")
    'package'
    >>> module_kind("csv")
    'module'
    >>> module_kind("nope_not_here")
    'missing'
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
    assert circle_area(1) == 3.14, f"circle_area(1) should be 3.14, got {circle_area(1)!r}"
    assert circle_area(2.5) == 19.63, f"circle_area(2.5) should be 19.63, got {circle_area(2.5)!r}"
    assert circle_area(0) == 0, "circle_area(0) should be 0"


def _test_ex2():
    got = score_summary([70, 80, 90, 100])
    assert got == (85, 85.0), f"expected (85, 85.0), got {got!r}"
    assert score_summary([3, 1, 2]) == (2, 2), "score_summary([3, 1, 2]) should be (2, 2)"


def _test_ex3():
    cases = {"Report.PDF": ".pdf", "archive.tar.gz": ".gz", "README": "", "photo.JPeg": ".jpeg"}
    for filename, expected in cases.items():
        got = get_extension(filename)
        assert got == expected, f"get_extension({filename!r}) should be {expected!r}, got {got!r}"


def _test_ex4():
    assert ring_area(5, 3) == 50.27, f"ring_area(5, 3) should be 50.27, got {ring_area(5, 3)!r}"
    assert ring_area(2, 2) == 0, "a ring with equal radii has area 0"


def _test_ex5():
    sqrt = load_function("math", "sqrt")
    assert callable(sqrt), "load_function should return the function object"
    assert sqrt(16) == 4.0, "load_function('math', 'sqrt')(16) should be 4.0"
    slug = load_function("toolkit.text", "slugify")
    assert slug("Hi There") == "hi-there", "should also work for toolkit.text.slugify"


def _test_ex6():
    got = available_modules(["json", "not_a_real_module_123", "csv"])
    expected = {"json": True, "not_a_real_module_123": False, "csv": True}
    assert got == expected, f"expected {expected}, got {got!r}"


def _test_ex7():
    import types

    import greetings
    import toolkit.text

    got = public_api(greetings)
    assert got == ["DEFAULT_GREETING", "farewell", "greet"], f"public_api(greetings) gave {got!r}"
    assert public_api(toolkit.text) == ["slugify", "word_count"], "toolkit.text has __all__ - use it"

    fake = types.ModuleType("fake")
    fake.visible = 1
    fake._hidden = 2
    fake.types = types   # a module stored inside a module - must be skipped
    got = public_api(fake)
    assert got == ["visible"], f"for a module without __all__, expected ['visible'], got {got!r}"


def _test_ex8():
    cases = {"sys": "built-in", "json": "package", "csv": "module", "nope_not_here": "missing"}
    for name, expected in cases.items():
        got = module_kind(name)
        assert got == expected, f"module_kind({name!r}) should be {expected!r}, got {got!r}"


if __name__ == "__main__":
    print("Day 19 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Circle area with math", _test_ex1),
        _check("Exercise 2 - Score summary", _test_ex2),
        _check("Exercise 3 - File extension", _test_ex3),
        _check("Exercise 4 - Ring area with toolkit", _test_ex4),
        _check("Exercise 5 - Load a function by name", _test_ex5),
        _check("Exercise 6 - Available modules", _test_ex6),
        _check("Exercise 7 - Public API", _test_ex7),
        _check("Exercise 8 - Module kind", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
