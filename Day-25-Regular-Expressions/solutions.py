"""
Day 25 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import re


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Extract all numbers
# -----------------------------------------------------------------------------
def find_numbers(text):
    """Return every whole number in the text as a list of ints."""
    # \d+ = one or more digits in a row. findall returns them as STRINGS,
    # so we convert each one with int().
    return [int(n) for n in re.findall(r"\d+", text)]

# PRO VERSION: for negative numbers too, allow an optional minus sign:
#     re.findall(r"-?\d+", text)
# GOTCHA: \d also matches non-ASCII digits like "٣". int() accepts them
#         too, but add re.ASCII if you only want 0-9.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Validate a PIN
# -----------------------------------------------------------------------------
PIN_RE = re.compile(r"\d{4}|\d{6}")


def is_valid_pin(pin):
    """Return True if `pin` is exactly 4 or exactly 6 digits."""
    # fullmatch requires the WHOLE string to match - "12345" fails because
    # neither \d{4} nor \d{6} can cover all five characters.
    return PIN_RE.fullmatch(pin) is not None

# GOTCHA: re.match(r"^\d{4}$", "1234\n") SUCCEEDS, because $ also matches just
#         before a trailing newline. fullmatch (or \Z) doesn't have that hole.
# PRO VERSION: without regex:  pin.isascii() and pin.isdigit() and len(pin) in (4, 6)


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Find hashtags
# -----------------------------------------------------------------------------
def find_hashtags(text):
    """Return the hashtags in the text without the '#'."""
    # The parentheses capture only the word part, and with a single group
    # findall returns just that group - so the '#' is left out for free.
    return re.findall(r"#(\w+)", text)


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Normalise whitespace
# -----------------------------------------------------------------------------
def normalize_spaces(text):
    """Collapse runs of whitespace into single spaces and strip both ends."""
    # \s+ matches any run of spaces, tabs and new lines; each run becomes " ".
    # strip() then removes the single space that may remain at either end.
    return re.sub(r"\s+", " ", text).strip()

# PRO VERSION: no regex needed! str.split() with no argument splits on runs of
#              whitespace and drops empty strings:
#     return " ".join(text.split())
# It's shorter and faster - always consider string methods first.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Parse a log line with named groups
# -----------------------------------------------------------------------------
LOG_RE = re.compile(
    r"""
    (?P<date>\d{4}-\d{2}-\d{2})   # 2026-12-02
    \s
    (?P<time>\d{2}:\d{2}:\d{2})   # 14:30:05
    \s
    \[(?P<level>[A-Z]+)\]         # [ERROR] - brackets escaped, level captured
    \s
    (?P<message>.*)               # everything else
    """,
    re.VERBOSE,
)


def parse_log_line(line):
    """Parse a log line into a dict, or return None if it doesn't match."""
    match = LOG_RE.fullmatch(line)
    # groupdict() builds the dict straight from the named groups.
    return match.groupdict() if match else None

# NOTE: in VERBOSE mode spaces in the pattern are ignored, which is why we use
#       \s for the real spaces between the parts.
# GOTCHA: .* is greedy, but that's what we want here: the message is the
#         whole rest of the line, even if it contains "[ok]".


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Mask email addresses
# -----------------------------------------------------------------------------
def mask_emails(text):
    """Replace the user part of each email with its first character + '***'."""
    # Group 1 captures the first character; [\w.+-]* eats the rest of the
    # user part (zero or more, so one-letter users work). \1 puts back the
    # first character in the replacement.
    return re.sub(r"([\w.+-])[\w.+-]*@", r"\1***@", text)

# PRO VERSION: a function replacement gives full control, e.g. keep 2 chars:
#     re.sub(r"([\w.+-]+)@", lambda m: m.group(1)[:2] + "***@", text)


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Strong password with lookaheads
# -----------------------------------------------------------------------------
STRONG_RE = re.compile(
    r"""
    (?=.*[a-z])            # somewhere ahead: a lowercase letter
    (?=.*[A-Z])            # somewhere ahead: an uppercase letter
    (?=.*\d)               # somewhere ahead: a digit
    (?=.*[^A-Za-z0-9\s])   # somewhere ahead: a symbol (not letter/digit/space)
    \S{8,}                 # then: 8+ characters, none of them whitespace
    """,
    re.VERBOSE,
)


def is_strong_password(password):
    """Return True if the password meets every strength rule."""
    # Each lookahead (?=...) checks a condition from the START without moving
    # forward, so all four checks look at the whole password. Then \S{8,}
    # (with fullmatch) consumes the entire string, enforcing length and
    # "no whitespace" at the same time.
    return STRONG_RE.fullmatch(password) is not None

# PRO VERSION: honestly, plain Python is easier to read AND to extend with
#              friendly error messages for each failed rule:
#     checks = [len(password) >= 8, any(c.islower() for c in password),
#               any(c.isupper() for c in password), any(c.isdigit() for c in password),
#               any(not c.isalnum() and not c.isspace() for c in password),
#               not any(c.isspace() for c in password)]
#     return all(checks)


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - camelCase to snake_case
# -----------------------------------------------------------------------------
def to_snake_case(name):
    """Convert camelCase / PascalCase to snake_case, keeping acronyms together."""
    # Step 1: put "_" before a Capital+lowercase word that follows anything:
    #         parseHTTPResponse -> parseHTTP_Response
    step1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    # Step 2: put "_" between a lowercase letter/digit and a capital:
    #         parseHTTP_Response -> parse_HTTP_Response
    step2 = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", step1)
    return step2.lower()

# PRO VERSION: one pass with lookarounds - insert "_" at positions that are
#              (lower/digit followed by Upper) OR (Upper followed by Upper+lower):
#     re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", "_", name).lower()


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
    print("Day 25 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
