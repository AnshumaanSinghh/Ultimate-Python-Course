"""
Day 03 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Store each answer in a VARIABLE with the exact name asked for. Always compute
answers with operators - don't type the final numbers yourself!

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Arithmetic workout
# Using a and b, create:
#     total           -> a plus b
#     difference      -> a minus b
#     product         -> a times b
#     quotient        -> a divided by b (true division)
#     floor_quotient  -> a floor-divided by b
#     remainder       -> the remainder of a divided by b
#     power           -> a to the power of b
# -----------------------------------------------------------------------------
a = 17
b = 5
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Seconds to h:m:s
# Split total_seconds into whole hours, leftover minutes and leftover seconds:
#     hours, minutes, seconds      (3725 seconds = 1 h, 2 min, 5 s)
# Hint: there are 3600 seconds in an hour. Use // and %.
# -----------------------------------------------------------------------------
total_seconds = 3725
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Even or not?
#     is_even -> True if number is even, False otherwise (use % and ==)
# -----------------------------------------------------------------------------
number = 42
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Score updates
# Starting from score = 10, use ONLY compound assignment operators to:
#     1. add 5          (+=)
#     2. multiply by 3  (*=)
#     3. subtract 7     (-=)
# The final score should be 38.
# -----------------------------------------------------------------------------
score = 10
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Chained comparisons
#     is_working_age -> True if age is at least 18 AND less than 65
#     is_teen        -> True if age is from 13 to 19 inclusive
# Use chained comparisons like 1 < x < 10.
# -----------------------------------------------------------------------------
age = 25
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Leap years
# A year is a leap year if it is divisible by 4 but NOT by 100,
# OR if it is divisible by 400.
#     is_leap_2024 -> leap-year test for year_a  (True)
#     is_leap_1900 -> leap-year test for year_b  (False - divisible by 100)
#     is_leap_2000 -> leap-year test for year_c  (True - divisible by 400)
# (Writing the same logic three times is annoying, right? On Day 14 you'll
#  learn functions, which fix exactly this problem.)
# -----------------------------------------------------------------------------
year_a = 2024
year_b = 1900
year_c = 2000
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Membership tests
#     has_at    -> True if "@" appears in email
#     is_gmail  -> True if "gmail" appears in email
#     not_spam  -> True if "spam" does NOT appear in email
# -----------------------------------------------------------------------------
email = "student@example.com"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Short-circuit tricks
# Use `or` / `and` (no if statements!) to create:
#     display_name -> nickname if it isn't empty, otherwise username
#     ratio        -> hits / attempts, but 0 when attempts is 0
#                     (must NOT crash with ZeroDivisionError)
#     close_enough -> True if 0.1 + 0.2 is within 1e-9 of 0.3
#                     (hint: abs() gives the size of a difference)
# -----------------------------------------------------------------------------
nickname = ""
username = "pythonista"
hits = 7
attempts = 0
# Write your code below this line 👇


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    print("Day 03 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
