"""
Day 06 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Store each answer in a VARIABLE with the exact name asked for.
Tip: after your code passes, change the given input values (e.g. number = 5)
and check by eye that your logic still gives the right answer. The self-check
only tests the values given here.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Positive, negative or zero
#     sign -> "positive", "negative" or "zero" depending on number
# -----------------------------------------------------------------------------
number = -7
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Even or odd
#     parity -> "even" or "odd" depending on value (use if / else and %)
# -----------------------------------------------------------------------------
value = 10
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Letter grades
#     grade -> "A" for 90 and above, "B" for 80-89, "C" for 70-79,
#              "D" for 60-69, otherwise "F"
# -----------------------------------------------------------------------------
score = 83
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Guest greeting
#     greeting -> "Hello, <username>!" if username is not empty,
#                 otherwise "Hello, Guest!"
# Rules: write it on ONE line with a conditional expression, and test the
# string's truthiness directly (don't compare with "").
# -----------------------------------------------------------------------------
username = ""
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Leap year with if / elif
#     is_leap -> True or False for year
# Rules (check them in a sensible order!):
#     divisible by 400 -> leap year
#     divisible by 100 -> NOT a leap year
#     divisible by 4   -> leap year
#     anything else    -> NOT a leap year
# -----------------------------------------------------------------------------
year = 1900
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Cinema ticket price
#     ticket_price -> an int, worked out from these rules:
#         under 5        -> 0
#         5 to 17        -> 8
#         18 to 64       -> 15
#         65 and over    -> 10
#     Members get 2 off the price - but the price can never go below 0.
# -----------------------------------------------------------------------------
age = 70
is_member = True
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Text adventure with match
# Use a match statement on the LOWERCASE version of command:
#     "n" or "north" -> message = "You walk north."
#     "s" or "south" -> message = "You walk south."
#     "e" or "east"  -> message = "You walk east."
#     "w" or "west"  -> message = "You walk west."
#     "q" or "quit"  -> message = "Goodbye!"
#     anything else  -> message = "I don't understand that."
# -----------------------------------------------------------------------------
command = "N"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - HTTP status categories
# Use match with GUARDS (case code if ...:) to set `category`:
#     404           -> "not found"      (more specific, so check it first!)
#     200 - 299     -> "success"
#     300 - 399     -> "redirect"
#     400 - 499     -> "client error"
#     500 - 599     -> "server error"
#     anything else -> "unknown"
# -----------------------------------------------------------------------------
status = 404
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


def _expect(var_name, expected):
    got = _get(var_name)
    assert got == expected, f"{var_name} should be {expected!r}, got {got!r}"


def _test_ex1():
    _expect("sign", "negative")


def _test_ex2():
    _expect("parity", "even")


def _test_ex3():
    _expect("grade", "B")


def _test_ex4():
    _expect("greeting", "Hello, Guest!")


def _test_ex5():
    got = _get("is_leap")
    assert got is False, f"is_leap should be False for 1900 (divisible by 100 but not 400), got {got!r}"


def _test_ex6():
    _expect("ticket_price", 8)


def _test_ex7():
    _expect("message", "You walk north.")


def _test_ex8():
    _expect("category", "not found")


if __name__ == "__main__":
    print("Day 06 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Positive, negative or zero", _test_ex1),
        _check("Exercise 2 - Even or odd", _test_ex2),
        _check("Exercise 3 - Letter grades", _test_ex3),
        _check("Exercise 4 - Guest greeting", _test_ex4),
        _check("Exercise 5 - Leap year", _test_ex5),
        _check("Exercise 6 - Cinema ticket price", _test_ex6),
        _check("Exercise 7 - Text adventure", _test_ex7),
        _check("Exercise 8 - HTTP status categories", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
