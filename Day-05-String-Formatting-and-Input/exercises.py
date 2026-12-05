"""
Day 05 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Store each answer in a VARIABLE with the exact name asked for. Build every
string with an f-string, using the given variables - don't type the values!
(We don't use input() here, so the self-check can run on its own. Variables
like user_input stand in for what a user would type.)

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Introduce yourself
#     intro -> "My name is Maya and I am 28 years old."
# -----------------------------------------------------------------------------
name = "Maya"
age = 28
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Rounding with .2f
#     pi_text -> "Pi is roughly 3.14"   (format pi to 2 decimal places)
# -----------------------------------------------------------------------------
pi = 3.14159265
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Expressions inside { }
#     bill -> "3 apples cost $1.50"
# Calculate the cost INSIDE the braces (apples * price) and show 2 decimals.
# -----------------------------------------------------------------------------
apples = 3
price = 0.5
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Converting "user input"
# Pretend the user typed "42" at an input() prompt.
#     number               -> user_input converted to an int   (42)
#     next_number_message  -> "The next number is 43"  (use number + 1)
# -----------------------------------------------------------------------------
user_input = "42"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A table row
#     row -> item left-aligned in 10 characters, then "|",
#            qty centred in 5 characters, then "|",
#            cost right-aligned in 8 characters with 2 decimals:
#            "Coffee    |  2  |    3.50"
# -----------------------------------------------------------------------------
item = "Coffee"
qty = 2
cost = 3.5
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Big numbers and percentages
#     population_text -> population with comma separators  "1,428,627,663"
#     growth_text     -> growth as a percentage with 2 decimals  "0.81%"
# -----------------------------------------------------------------------------
population = 1428627663
growth = 0.0081
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - A digital clock
#     clock -> "07:05:09"  (each part zero-padded to 2 digits)
# -----------------------------------------------------------------------------
hours = 7
minutes = 5
seconds = 9
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Dynamic width and = debugging
#     receipt_line -> label left-aligned and padded with DOTS to `width`
#                     characters (use the width VARIABLE inside the spec!),
#                     then amount right-aligned in 10 characters with comma
#                     separators and 2 decimals:
#                     "Total.......  1,234.50"
#     debug_text   -> the f-string = shortcut for amount:  "amount=1234.5"
# -----------------------------------------------------------------------------
label = "Total"
amount = 1234.5
width = 12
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
    _expect("intro", "My name is Maya and I am 28 years old.")


def _test_ex2():
    _expect("pi_text", "Pi is roughly 3.14")


def _test_ex3():
    _expect("bill", "3 apples cost $1.50")


def _test_ex4():
    got = _get("number")
    assert type(got) is int and got == 42, f"number should be the int 42, got {got!r}"
    _expect("next_number_message", "The next number is 43")


def _test_ex5():
    _expect("row", "Coffee    |  2  |    3.50")


def _test_ex6():
    _expect("population_text", "1,428,627,663")
    _expect("growth_text", "0.81%")


def _test_ex7():
    _expect("clock", "07:05:09")


def _test_ex8():
    _expect("receipt_line", "Total.......  1,234.50")
    _expect("debug_text", "amount=1234.5")


if __name__ == "__main__":
    print("Day 05 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Introduce yourself", _test_ex1),
        _check("Exercise 2 - Rounding with .2f", _test_ex2),
        _check("Exercise 3 - Expressions inside { }", _test_ex3),
        _check("Exercise 4 - Converting user input", _test_ex4),
        _check("Exercise 5 - A table row", _test_ex5),
        _check("Exercise 6 - Big numbers and percentages", _test_ex6),
        _check("Exercise 7 - A digital clock", _test_ex7),
        _check("Exercise 8 - Dynamic width and = debugging", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
