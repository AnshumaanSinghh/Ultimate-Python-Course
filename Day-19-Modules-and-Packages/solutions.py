"""
Day 19 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# PEP 8 import order: standard library first (alphabetical), then
# third-party packages (none today), then local modules - each group
# separated by a blank line.
import importlib
import importlib.util
import inspect
import math
import os.path
import statistics as stats

from toolkit.geometry import circle_area as toolkit_circle_area


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Circle area with math
# -----------------------------------------------------------------------------
def circle_area(radius):
    """Return pi * r^2 rounded to 2 decimals."""
    # math.pi is far more precise than 3.14 (3.141592653589793).
    return round(math.pi * radius ** 2, 2)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Score summary with statistics
# -----------------------------------------------------------------------------
def score_summary(scores):
    """Return (mean, median) using the statistics module."""
    # `import statistics as stats` gives the module a shorter local name.
    return stats.mean(scores), stats.median(scores)

# PRO TIP: statistics.mean keeps exact types where it can (ints and
# Fractions stay exact); statistics.fmean (3.8+) always returns a float and
# is much faster for large lists of floats.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - File extension with os.path
# -----------------------------------------------------------------------------
def get_extension(filename):
    """Return the lowercase extension (with the dot) or ''."""
    # splitext splits at the LAST dot: "archive.tar.gz" -> ("archive.tar", ".gz")
    # and returns '' as the extension when there is none.
    _root, extension = os.path.splitext(filename)
    return extension.lower()

# PRO VERSION: pathlib (Day 21) is the modern, object-oriented alternative:
#     from pathlib import Path
#     return Path(filename).suffix.lower()
# Path("archive.tar.gz").suffixes gives ['.tar', '.gz'] if you need both.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Ring area using the local toolkit package
# -----------------------------------------------------------------------------
def ring_area(outer_radius, inner_radius):
    """Area of a ring, using toolkit's circle_area."""
    # Our module ALSO defines circle_area (Exercise 1), so the import at the
    # top uses `as toolkit_circle_area` to avoid one name hiding the other.
    area = toolkit_circle_area(outer_radius) - toolkit_circle_area(inner_radius)
    return round(area, 2)

# WHY round at the END: rounding each circle first would add two rounding
# errors together. Keep full precision until you present the result.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Load a function by name with importlib
# -----------------------------------------------------------------------------
def load_function(module_name, function_name):
    """Import a module by name and return one of its attributes."""
    module = importlib.import_module(module_name)   # like `import <module_name>`
    return getattr(module, function_name)           # like module.<function_name>

# WHY this matters: plugin systems, config-driven apps and frameworks (Django
# settings, pytest plugins, entry points) all import code from strings.
# PRO VERSION: accept a single "module:attribute" string, the format used by
# packaging entry points and tools like uvicorn ("app.main:app"):
#     def load(path):
#         module_name, _, attr = path.partition(":")
#         return getattr(importlib.import_module(module_name), attr)
# SECURITY: never import names taken straight from untrusted user input.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Which modules are available?
# -----------------------------------------------------------------------------
def available_modules(names):
    """Map each module name to whether it can be imported (without importing)."""
    # find_spec only LOCATES the module - its code isn't executed, so this is
    # fast and has no side effects.
    return {name: importlib.util.find_spec(name) is not None for name in names}

# PRO TIP: the classic way to handle OPTIONAL dependencies is EAFP (Day 22):
#     try:
#         import numpy as np
#     except ImportError:
#         np = None
# Use find_spec when you only want to know, not to import.
# GOTCHA: find_spec("a.b") imports the parent package "a" to find "b".


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A module's public API
# -----------------------------------------------------------------------------
def public_api(module):
    """Return the sorted public names of a module."""
    # An explicit __all__ is the module author's own statement of the API.
    if hasattr(module, "__all__"):
        return sorted(module.__all__)
    return sorted(
        name
        for name in dir(module)
        if not name.startswith("_")
        and not inspect.ismodule(getattr(module, name))   # skip `import x` names
    )

# PRO TIP: modules can still "leak" names they imported with
# `from x import y` (e.g. a module doing `from math import pi` would list
# 'pi'). That's one reason libraries define __all__ explicitly. Tools like
# pdoc/Sphinx and IDE auto-complete honour __all__ too.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - What kind of module is it?
# -----------------------------------------------------------------------------
def module_kind(name):
    """Return 'missing', 'built-in', 'package' or 'module'."""
    spec = importlib.util.find_spec(name)
    if spec is None:
        return "missing"
    if spec.origin == "built-in":                # compiled into the interpreter
        return "built-in"
    if spec.submodule_search_locations is not None:   # packages have a search path
        return "package"
    return "module"

# PRO TIP: other origins you may meet: "frozen" (3.11 freezes start-up
# modules like os and codecs into the binary for faster start-up), paths to
# .pyd/.so files for C extensions (e.g. math on Linux), and None for
# namespace packages. Note that `math` is built-in on Windows but an
# extension module on most Linux builds - which is why the test avoids it!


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
    print("Day 19 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
