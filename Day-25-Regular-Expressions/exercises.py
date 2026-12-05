"""
Day 25 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Remember: write every pattern as a raw string, e.g. r"\\d+".
Test patterns interactively at https://regex101.com (Python flavour).

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import re


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Extract all numbers
# -----------------------------------------------------------------------------
def find_numbers(text):
    """Return every whole number in the text as a list of ints.

    >>> find_numbers("Room 101 is on floor 3, not 12.")
    [101, 3, 12]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Validate a PIN
# -----------------------------------------------------------------------------
def is_valid_pin(pin):
    """Return True if `pin` is EXACTLY 4 or EXACTLY 6 digits, else False.

    >>> is_valid_pin("1234"), is_valid_pin("123456"), is_valid_pin("12345")
    (True, True, False)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Find hashtags
# -----------------------------------------------------------------------------
def find_hashtags(text):
    """Return the hashtags in the text WITHOUT the '#', in order.
    A hashtag is '#' followed by one or more word characters.

    >>> find_hashtags("Love #Python and #regex! #2026")
    ['Python', 'regex', '2026']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Normalise whitespace
# -----------------------------------------------------------------------------
def normalize_spaces(text):
    """Replace every run of whitespace (spaces, tabs, new lines) with a single
    space, and remove whitespace from both ends.

    >>> normalize_spaces("  hello   \\t world \\n ")
    'hello world'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Parse a log line with named groups
# -----------------------------------------------------------------------------
def parse_log_line(line):
    """Parse lines shaped like:
        2026-12-02 14:30:05 [ERROR] Disk full
    and return a dict with keys 'date', 'time', 'level', 'message'.
    The level is one or more CAPITAL letters. Return None if the line
    doesn't have this shape.

    >>> parse_log_line("2026-12-02 14:30:05 [ERROR] Disk full")["level"]
    'ERROR'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Mask email addresses
# -----------------------------------------------------------------------------
def mask_emails(text):
    """Hide the user part of every email address, keeping only its first
    character followed by '***'. The domain stays the same.
    The user part may contain letters, digits, '_', '.', '+' and '-'.

    >>> mask_emails("Mail ana.silva@example.com or bo@test.org.")
    'Mail a***@example.com or b***@test.org.'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Strong password with lookaheads
# -----------------------------------------------------------------------------
def is_strong_password(password):
    """Return True only if the password:
      - is at least 8 characters long
      - contains a lowercase letter, an uppercase letter and a digit
      - contains a symbol: any character that is NOT a letter, digit or whitespace
      - contains NO whitespace at all
    Pro challenge: do it with ONE regular expression using lookaheads (?=...).

    >>> is_strong_password("Passw0rd!"), is_strong_password("password1!")
    (True, False)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - camelCase to snake_case
# -----------------------------------------------------------------------------
def to_snake_case(name):
    """Convert camelCase / PascalCase identifiers to snake_case.
    Runs of capitals (acronyms) stay together as one word.

    >>> to_snake_case("parseHTTPResponse")
    'parse_http_response'
    >>> to_snake_case("getUserID")
    'get_user_id'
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
    assert find_numbers("Room 101 is on floor 3, not 12.") == [101, 3, 12], "expected [101, 3, 12] (as ints)"
    assert find_numbers("no digits here") == [], "no numbers should give []"


def _test_ex2():
    for pin, expected in [("1234", True), ("123456", True), ("12345", False), ("12a4", False),
                          ("", False), ("1234567", False), ("1234\n", False)]:
        assert is_valid_pin(pin) is expected, f"is_valid_pin({pin!r}) should be {expected}"


def _test_ex3():
    assert find_hashtags("Love #Python and #regex! #2026") == ["Python", "regex", "2026"], "expected ['Python', 'regex', '2026']"
    assert find_hashtags("no tags # here") == [], "a lone # is not a hashtag"


def _test_ex4():
    assert normalize_spaces("  hello   \t world \n ") == "hello world", "expected 'hello world'"
    assert normalize_spaces("a\n\nb   c") == "a b c", "expected 'a b c'"


def _test_ex5():
    expected = {"date": "2026-12-02", "time": "14:30:05", "level": "ERROR", "message": "Disk full"}
    result = parse_log_line("2026-12-02 14:30:05 [ERROR] Disk full")
    assert result == expected, f"expected {expected}, got {result}"
    result = parse_log_line("2026-01-31 08:00:00 [INFO] Started: port 8080 [ok]")
    assert result is not None and result["message"] == "Started: port 8080 [ok]", "message is everything after the level"
    assert parse_log_line("garbage line") is None, "non-matching lines should give None"


def _test_ex6():
    result = mask_emails("Mail ana.silva@example.com or bo@test.org.")
    assert result == "Mail a***@example.com or b***@test.org.", f"got {result!r}"
    assert mask_emails("x@y.io") == "x***@y.io", "a one-character user part still gets ***"
    assert mask_emails("no emails") == "no emails", "text without emails stays the same"


def _test_ex7():
    cases = [("Passw0rd!", True), ("C0mpl3x_Pass", True), ("password1!", False), ("PASSWORD1!", False),
             ("Password!", False), ("Password1", False), ("Pa1!", False), ("Pass word1!", False)]
    for pw, expected in cases:
        assert is_strong_password(pw) is expected, f"is_strong_password({pw!r}) should be {expected}"


def _test_ex8():
    cases = {"parseHTTPResponse": "parse_http_response", "HTTPServer": "http_server", "getUserID": "get_user_id",
             "already_snake": "already_snake", "CamelCase": "camel_case", "simple": "simple"}
    for name, expected in cases.items():
        result = to_snake_case(name)
        assert result == expected, f"to_snake_case({name!r}) should be {expected!r}, got {result!r}"


if __name__ == "__main__":
    print("Day 25 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Extract all numbers", _test_ex1),
        _check("Exercise 2 - Validate a PIN", _test_ex2),
        _check("Exercise 3 - Find hashtags", _test_ex3),
        _check("Exercise 4 - Normalise whitespace", _test_ex4),
        _check("Exercise 5 - Parse a log line", _test_ex5),
        _check("Exercise 6 - Mask email addresses", _test_ex6),
        _check("Exercise 7 - Strong password", _test_ex7),
        _check("Exercise 8 - camelCase to snake_case", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
