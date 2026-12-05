"""
Day 03 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Arithmetic workout
# -----------------------------------------------------------------------------
a = 17
b = 5

total = a + b              # 22
difference = a - b         # 12
product = a * b            # 85
quotient = a / b           # 3.4 - "/" always gives a float
floor_quotient = a // b    # 3   - how many whole 5s fit into 17
remainder = a % b          # 2   - what's left: 17 - 3 * 5
power = a ** b             # 1419857 - Python ints never overflow, so big is fine

# PRO TIP: floor_quotient * b + remainder == a is ALWAYS true in Python.
assert floor_quotient * b + remainder == a


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Seconds to h:m:s
# -----------------------------------------------------------------------------
total_seconds = 3725

hours = total_seconds // 3600              # 1 whole hour (3600 s)
minutes = (total_seconds % 3600) // 60     # 125 s left over -> 2 whole minutes
seconds = total_seconds % 60               # 5 s left over

# Why does `total_seconds % 60` work for seconds? Hours and minutes are both
# whole multiples of 60 seconds, so they never affect the remainder.

# PRO VERSION: divmod() returns (quotient, remainder) in one step:
#     hours, rest = divmod(total_seconds, 3600)
#     minutes, seconds = divmod(rest, 60)


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Even or not?
# -----------------------------------------------------------------------------
number = 42

# An even number leaves no remainder when divided by 2.
# The comparison == already produces True/False, so no "if" is needed.
is_even = number % 2 == 0

# PRO VERSION: (number & 1) == 0 checks the lowest binary digit - same result,
# but % 2 is clearer and just as fast in Python. Prefer clarity.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Score updates
# -----------------------------------------------------------------------------
score = 10
score += 5     # 15
score *= 3     # 45
score -= 7     # 38


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Chained comparisons
# -----------------------------------------------------------------------------
age = 25

is_working_age = 18 <= age < 65    # same as (18 <= age) and (age < 65)
is_teen = 13 <= age <= 19          # "inclusive" means use <= on both ends

# PRO TIP: in a chain, the middle value is evaluated only ONCE. That matters if
# it's an expensive expression: 0 < slow_calculation() < 100.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Leap years
# -----------------------------------------------------------------------------
year_a = 2024
year_b = 1900
year_c = 2000

# The parentheses make the rule readable, even though `and` already binds
# tighter than `or`.
is_leap_2024 = (year_a % 4 == 0 and year_a % 100 != 0) or year_a % 400 == 0
is_leap_1900 = (year_b % 4 == 0 and year_b % 100 != 0) or year_b % 400 == 0
is_leap_2000 = (year_c % 4 == 0 and year_c % 100 != 0) or year_c % 400 == 0

# PRO VERSION: the standard library already has this:
#     import calendar
#     calendar.isleap(2024)  -> True
# Reach for the standard library before writing your own date logic!


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Membership tests
# -----------------------------------------------------------------------------
email = "student@example.com"

has_at = "@" in email              # True
is_gmail = "gmail" in email        # False
not_spam = "spam" not in email     # True - `not in` reads better than not (... in ...)

# GOTCHA: membership is case-sensitive. "GMAIL" in "x@gmail.com" is False.
#         Normalise first with .lower() (Day 4).


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Short-circuit tricks
# -----------------------------------------------------------------------------
nickname = ""
username = "pythonista"
hits = 7
attempts = 0

# `or` returns the first TRUTHY operand. "" is falsy, so we get username.
display_name = nickname or username

# `and` returns the first FALSY operand (or the last one). attempts is 0 (falsy),
# so Python returns 0 and NEVER evaluates hits / attempts - no crash.
ratio = attempts and hits / attempts

# Floats aren't exact, so compare the size of the difference with a tolerance.
close_enough = abs((0.1 + 0.2) - 0.3) < 1e-9

# PRO VERSION: math.isclose handles relative tolerance for big and small numbers:
#     import math
#     close_enough = math.isclose(0.1 + 0.2, 0.3)
# GOTCHA: `x or default` treats 0, 0.0 and "" as "missing". If 0 is a valid
#         value, write an explicit check (Day 6):  x if x is not None else default


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
def _get(name):
    """Return the variable called `name`, or fail with a friendly message."""
    assert name in globals(), f"create a variable called {name}"
    return globals()[name]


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
    expected = {
        "total": 22, "difference": 12, "product": 85, "quotient": 3.4,
        "floor_quotient": 3, "remainder": 2, "power": 1419857,
    }
    for var_name, value in expected.items():
        got = _get(var_name)
        assert got == value, f"{var_name} should be {value}, got {got!r}"
    assert type(_get("quotient")) is float, "quotient should be a float (use /)"
    assert type(_get("floor_quotient")) is int, "floor_quotient should be an int (use //)"


def _test_ex2():
    got = (_get("hours"), _get("minutes"), _get("seconds"))
    assert got == (1, 2, 5), f"expected hours=1, minutes=2, seconds=5, got {got}"


def _test_ex3():
    assert _get("is_even") is True, "is_even should be True for 42 (use number % 2 == 0)"


def _test_ex4():
    assert _get("score") == 38, f"score should end at 38 ((10 + 5) * 3 - 7), got {_get('score')!r}"


def _test_ex5():
    assert _get("is_working_age") is True, "is_working_age should be True for age 25"
    assert _get("is_teen") is False, "is_teen should be False for age 25"


def _test_ex6():
    assert _get("is_leap_2024") is True, "2024 IS a leap year (divisible by 4, not by 100)"
    assert _get("is_leap_1900") is False, "1900 is NOT a leap year (divisible by 100 but not 400)"
    assert _get("is_leap_2000") is True, "2000 IS a leap year (divisible by 400)"


def _test_ex7():
    assert _get("has_at") is True, 'has_at should be True ("@" in email)'
    assert _get("is_gmail") is False, 'is_gmail should be False ("gmail" in email)'
    assert _get("not_spam") is True, 'not_spam should be True ("spam" not in email)'


def _test_ex8():
    assert _get("display_name") == "pythonista", f"display_name should fall back to username, got {_get('display_name')!r}"
    assert _get("ratio") == 0, f"ratio should be 0 when attempts is 0, got {_get('ratio')!r}"
    assert _get("close_enough") is True, "close_enough should be True: abs((0.1 + 0.2) - 0.3) < 1e-9"


if __name__ == "__main__":
    print("Day 03 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Arithmetic workout", _test_ex1),
        _check("Exercise 2 - Seconds to h:m:s", _test_ex2),
        _check("Exercise 3 - Even or not?", _test_ex3),
        _check("Exercise 4 - Score updates", _test_ex4),
        _check("Exercise 5 - Chained comparisons", _test_ex5),
        _check("Exercise 6 - Leap years", _test_ex6),
        _check("Exercise 7 - Membership tests", _test_ex7),
        _check("Exercise 8 - Short-circuit tricks", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
