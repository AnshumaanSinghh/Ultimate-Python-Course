"""
Day 40 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import operator
import re


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Am I in a venv?
# -----------------------------------------------------------------------------
# A venv's pyvenv.cfg makes Python set sys.prefix to the venv folder, while
# sys.base_prefix keeps pointing at the real installation. Different = venv.
def is_virtualenv(prefix: str, base_prefix: str) -> bool:
    return prefix != base_prefix

# PRO VERSION: in a real program you'd just check the live values:
#     import sys
#     IN_VENV = sys.prefix != sys.base_prefix
# Tools also look at the VIRTUAL_ENV environment variable, but that is only set
# by the activate script - running .venv/bin/python directly doesn't set it.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - The activate command
# -----------------------------------------------------------------------------
# A backslash starts an escape sequence in Python strings ("\n" = new line), so
# a literal backslash is written "\\". (A raw string r".venv\Scripts\activate"
# works too.)
def activate_command(platform: str) -> str:
    platform = platform.lower()
    if platform == "windows":
        return ".venv\\Scripts\\activate"
    if platform in ("macos", "linux"):
        return "source .venv/bin/activate"
    raise ValueError(f"unknown platform: {platform!r}")

# NOTE: PowerShell users run .venv\Scripts\Activate.ps1 and fish users run
#       source .venv/bin/activate.fish - every shell has its own script.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Parse one requirements line
# -----------------------------------------------------------------------------
def parse_requirement(line: str) -> tuple[str, str] | None:
    line = line.split("#", 1)[0].strip()    # cut off any comment, then spaces
    if not line:
        return None
    # partition() splits on the FIRST "==" and always returns 3 parts:
    # ("numpy ", "==", " 1.26.4"). If "==" is missing, the middle part is "".
    name, separator, version = line.partition("==")
    if not separator:
        return None                         # not pinned - nothing to return
    return name.strip(), version.strip()


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Compare versions properly
# -----------------------------------------------------------------------------
def parse_version(text: str) -> tuple[int, ...]:
    # Tuples compare element by element, and ints compare numerically,
    # so (1, 10, 0) > (1, 9, 9) - exactly what we want.
    return tuple(int(part) for part in text.strip().split("."))


def _pad(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Pad the shorter tuple with zeros so "2.0" and "2.0.0" compare equal."""
    width = max(len(a), len(b))
    return a + (0,) * (width - len(a)), b + (0,) * (width - len(b))


def is_newer(a: str, b: str) -> bool:
    left, right = _pad(parse_version(a), parse_version(b))
    return left > right

# GOTCHA: without padding, (2, 0, 0) > (2, 0) is True, because a longer tuple
# with an equal prefix counts as "bigger".
# PRO VERSION: real version strings include things like "2.0rc1", "1.0.post2"
# and "1!2.0". Use packaging.version.Version, which implements PEP 440:
#     Version("1.10") > Version("1.9")   -> True


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Semantic version bump
# -----------------------------------------------------------------------------
def bump_version(version: str, part: str) -> str:
    major, minor, patch = parse_version(version)   # unpacking checks there are 3 parts
    if part == "major":
        return f"{major + 1}.0.0"
    if part == "minor":
        return f"{major}.{minor + 1}.0"
    if part == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise ValueError(f"part must be 'major', 'minor' or 'patch', not {part!r}")

# PRO VERSION: tools like bump-my-version, or "hatch version minor", update
# the version in pyproject.toml, create a git tag and more - all automatically.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Read a whole requirements file
# -----------------------------------------------------------------------------
def normalize_name(name: str) -> str:
    # PEP 503: runs of -, _ and . become one "-", and everything is lowercase.
    return re.sub(r"[-_.]+", "-", name).lower()


def read_requirements(text: str) -> dict[str, str]:
    result: dict[str, str] = {}
    for raw_line in text.splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or line.startswith("-"):      # blanks and options (-r, -e, --hash)
            continue
        name, separator, version = line.partition("==")
        result[normalize_name(name.strip())] = version.strip() if separator else "*"
    return result

# PRO VERSION: packaging.requirements.Requirement parses the full syntax:
# extras ("requests[socks]"), markers ('; python_version < "3.11"'), URLs...
# Hand-rolled parsers are fine for learning. Use packaging in real tools.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Does a version satisfy a specifier?
# -----------------------------------------------------------------------------
# Two-character operators come FIRST, otherwise ">=1.0" would match ">" and
# leave "=1.0" as the version.
_COMPARISONS = {
    "==": operator.eq,
    "!=": operator.ne,
    ">=": operator.ge,
    "<=": operator.le,
    ">": operator.gt,
    "<": operator.lt,
}
_OPERATORS = ("~=", "==", "!=", ">=", "<=", ">", "<")


def _satisfies_clause(version: tuple[int, ...], clause: str) -> bool:
    for op in _OPERATORS:
        if clause.startswith(op):
            target = parse_version(clause[len(op):])
            break
    else:                                          # the loop finished without break
        raise ValueError(f"unknown operator in {clause!r}")

    if op == "~=":
        # ~=X.Y means >=X.Y and ==X.*     ~=X.Y.Z means >=X.Y.Z and ==X.Y.*
        if len(target) < 2:
            raise ValueError("~= needs at least two version parts, e.g. ~=1.4")
        prefix_length = len(target) - 1
        left, right = _pad(version, target)
        return left >= right and left[:prefix_length] == target[:prefix_length]

    left, right = _pad(version, target)
    return _COMPARISONS[op](left, right)


def satisfies(version: str, spec: str) -> bool:
    parsed = parse_version(version)
    clauses = [c for c in spec.replace(" ", "").split(",") if c]
    # all() of an empty list is True, so "" (no constraints) is satisfied.
    return all(_satisfies_clause(parsed, clause) for clause in clauses)

# PRO VERSION:
#     from packaging.specifiers import SpecifierSet
#     "2.35.1" in SpecifierSet("~=2.31")    -> True
# It also handles pre-releases, wildcards (==2.*) and local versions.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A tiny dependency resolver
# -----------------------------------------------------------------------------
def pick_version(available: list[str], specs: list[str]) -> str | None:
    candidates = [v for v in available if all(satisfies(v, spec) for spec in specs)]
    # max() with key=parse_version picks the numerically highest version;
    # default=None covers the "nothing fits" case without an if-statement.
    return max(candidates, key=parse_version, default=None)

# PRO TIP: this is the heart of what pip's resolver does - but for EVERY
# package at once, where choosing a version of one package changes the
# constraints on others. When a choice leads to a conflict, the resolver
# BACKTRACKS and tries an older version. That search can explode, which is why
# lock files (pip-compile, uv lock, poetry.lock) store the answer once.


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
    print("Day 40 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
