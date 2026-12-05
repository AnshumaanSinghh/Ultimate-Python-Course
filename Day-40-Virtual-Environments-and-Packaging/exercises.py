"""
Day 40 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace the stub with your own code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Today's exercises build the small pieces that tools like pip are made of:
detecting a venv, reading requirements files, comparing versions and
checking version specifiers.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import re  # noqa: F401  (useful for Exercise 6)


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Am I in a venv?
# Return True if a Python with these two values is running inside a virtual
# environment. (Remember: inside a venv, sys.prefix != sys.base_prefix.)
#     is_virtualenv("/proj/.venv", "/usr")  -> True
#     is_virtualenv("/usr", "/usr")         -> False
# -----------------------------------------------------------------------------
def is_virtualenv(prefix: str, base_prefix: str) -> bool:
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - The activate command
# Return the command that activates a venv called .venv:
#     "windows"            -> .venv\Scripts\activate
#     "macos" or "linux"   -> source .venv/bin/activate
# Careful: in a Python string, a backslash must be written twice:
#     ".venv\\Scripts\\activate"
# Ignore upper/lower case. Raise ValueError for anything else.
# -----------------------------------------------------------------------------
def activate_command(platform: str) -> str:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Parse one requirements line
# Turn a pinned requirement into a (name, version) tuple. Return None for
# blank lines and comment lines. Ignore extra spaces and "# comments" at the end.
#     "requests==2.32.3"              -> ("requests", "2.32.3")
#     "  numpy == 1.26.4  # maths"    -> ("numpy", "1.26.4")
#     "# just a comment"              -> None
#     ""                              -> None
# -----------------------------------------------------------------------------
def parse_requirement(line: str) -> tuple[str, str] | None:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Compare versions properly
# a) parse_version("1.10.2") -> (1, 10, 2)
# b) is_newer(a, b) -> True if version a is newer than version b.
#        is_newer("1.10.0", "1.9.9") -> True   (strings would get this wrong!)
#        is_newer("2.0", "2.0")      -> False
# -----------------------------------------------------------------------------
def parse_version(text: str) -> tuple[int, ...]:
    pass  # TODO


def is_newer(a: str, b: str) -> bool:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Semantic version bump
# Bump a MAJOR.MINOR.PATCH version. Bumping a part resets the parts after it.
#     bump_version("1.4.2", "patch") -> "1.4.3"
#     bump_version("1.4.2", "minor") -> "1.5.0"
#     bump_version("1.4.2", "major") -> "2.0.0"
# Raise ValueError for any other part name.
# -----------------------------------------------------------------------------
def bump_version(version: str, part: str) -> str:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Read a whole requirements file
# Given the TEXT of a requirements file, return {normalised_name: version}.
# - Skip blank lines, comments, and option lines starting with "-" (like -r).
# - Lines without "==" (e.g. "rich") get the version "*" (meaning "any").
# - Normalise names like pip does (PEP 503): lowercase, and runs of "-", "_"
#   or "." become a single "-".   "Charset_Normalizer" -> "charset-normalizer"
# -----------------------------------------------------------------------------
def read_requirements(text: str) -> dict[str, str]:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Does a version satisfy a specifier?
# Support the operators  ==  !=  >=  <=  >  <  ~=
# and comma-separated combinations (ALL parts must be satisfied):
#     satisfies("2.31.0", ">=2.31")       -> True
#     satisfies("3.0.0", ">=2.31,<3")     -> False
#     satisfies("1.0", "==1.0.0")         -> True   (missing parts count as 0)
#     satisfies("2.35.1", "~=2.31")       -> True   (~=2.31 means >=2.31 and 2.*)
#     satisfies("1.5.0", "~=1.4.2")       -> False  (~=1.4.2 means >=1.4.2 and 1.4.*)
#     satisfies("1.0", "")                -> True   (no constraints)
# Ignore spaces. Raise ValueError for an unknown operator like "=>1.0".
# Tip: check two-character operators before one-character ones!
# -----------------------------------------------------------------------------
def satisfies(version: str, spec: str) -> bool:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A tiny dependency resolver
# Several packages each put a constraint on the same dependency. Pick the
# HIGHEST available version that satisfies ALL the specifiers, or None.
#     pick_version(["1.0.0", "1.2.0", "1.10.0", "2.0.0"], [">=1.1", "<2"]) -> "1.10.0"
#     pick_version(["1.0", "2.0"], [">=3"])                                -> None
# (Use your satisfies() and parse_version() from above.)
# -----------------------------------------------------------------------------
def pick_version(available: list[str], specs: list[str]) -> str | None:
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


def _raises(func, *args):
    try:
        func(*args)
    except ValueError:
        return True
    return False


def _test_ex1():
    assert is_virtualenv("/proj/.venv", "/usr") is True, "different prefixes -> True"
    assert is_virtualenv("/usr", "/usr") is False, "same prefixes -> False"


def _test_ex2():
    assert activate_command("windows") == ".venv\\Scripts\\activate", "windows -> .venv\\Scripts\\activate"
    assert activate_command("Linux") == "source .venv/bin/activate", "linux -> source .venv/bin/activate"
    assert activate_command("macos") == "source .venv/bin/activate", "macos -> source .venv/bin/activate"
    assert _raises(activate_command, "amiga"), "an unknown platform should raise ValueError"


def _test_ex3():
    assert parse_requirement("requests==2.32.3") == ("requests", "2.32.3"), "requests==2.32.3 -> ('requests', '2.32.3')"
    assert parse_requirement("  numpy == 1.26.4  # maths") == ("numpy", "1.26.4"), "spaces and comments are ignored"
    assert parse_requirement("# just a comment") is None, "comment lines -> None"
    assert parse_requirement("   ") is None, "blank lines -> None"


def _test_ex4():
    assert parse_version("1.10.2") == (1, 10, 2), "parse_version('1.10.2') should be (1, 10, 2)"
    assert is_newer("1.10.0", "1.9.9") is True, "1.10.0 is newer than 1.9.9"
    assert is_newer("2.0", "2.0") is False, "a version isn't newer than itself"
    assert is_newer("0.9", "1.0") is False, "0.9 is older than 1.0"


def _test_ex5():
    assert bump_version("1.4.2", "patch") == "1.4.3", "patch bump: 1.4.2 -> 1.4.3"
    assert bump_version("1.4.2", "minor") == "1.5.0", "minor bump resets patch: 1.4.2 -> 1.5.0"
    assert bump_version("1.4.2", "major") == "2.0.0", "major bump resets minor and patch: 1.4.2 -> 2.0.0"
    assert _raises(bump_version, "1.4.2", "huge"), "an unknown part should raise ValueError"


def _test_ex6():
    text = """
    # production dependencies
    -r base.txt
    Requests==2.32.3
    Charset_Normalizer==3.3.2   # pulled in by requests
    rich
    zope.interface==6.4
    """
    expected = {"requests": "2.32.3", "charset-normalizer": "3.3.2", "rich": "*", "zope-interface": "6.4"}
    result = read_requirements(text)
    assert result == expected, f"expected {expected}, got {result}"


def _test_ex7():
    cases = [
        ("2.31.0", ">=2.31", True), ("3.0.0", ">=2.31,<3", False), ("2.99", ">=2.31, <3", True),
        ("1.0", "==1.0.0", True), ("2.30.1", "!=2.30.1", False), ("1.2", "> 1.1", True),
        ("1.1", "<1.1", False), ("1.1", "<=1.1", True), ("2.35.1", "~=2.31", True),
        ("3.0", "~=2.31", False), ("1.4.9", "~=1.4.2", True), ("1.5.0", "~=1.4.2", False),
        ("1.0", "", True),
    ]
    for version, spec, expected in cases:
        assert satisfies(version, spec) is expected, f"satisfies({version!r}, {spec!r}) should be {expected}"
    assert _raises(satisfies, "1.0", "=>1.0"), "an unknown operator should raise ValueError"


def _test_ex8():
    available = ["1.0.0", "1.2.0", "1.10.0", "2.0.0"]
    assert pick_version(available, [">=1.1", "<2"]) == "1.10.0", "the highest version in range is 1.10.0"
    assert pick_version(available, []) == "2.0.0", "with no constraints, pick the highest version"
    assert pick_version(["1.0", "2.0"], [">=3"]) is None, "no version fits -> None"


if __name__ == "__main__":
    print("Day 40 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Am I in a venv?", _test_ex1),
        _check("Exercise 2 - The activate command", _test_ex2),
        _check("Exercise 3 - Parse one requirements line", _test_ex3),
        _check("Exercise 4 - Compare versions properly", _test_ex4),
        _check("Exercise 5 - Semantic version bump", _test_ex5),
        _check("Exercise 6 - Read a whole requirements file", _test_ex6),
        _check("Exercise 7 - Version specifiers", _test_ex7),
        _check("Exercise 8 - A tiny dependency resolver", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
