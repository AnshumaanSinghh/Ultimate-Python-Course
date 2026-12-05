"""
Day 09 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Make a shopping list
# Create a variable called `shopping` that is a list of these 4 strings,
# in this order:  "milk", "eggs", "bread", "butter"
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - First, last and middle
# Using indexing and slicing on `planets` (don't type the names yourself!),
# create three variables:
#   first_planet   -> the first item            ("Mercury")
#   last_planet    -> the last item, using a NEGATIVE index  ("Jupiter")
#   middle_three   -> a list of the 2nd, 3rd and 4th items
#                     (["Venus", "Earth", "Mars"])
# -----------------------------------------------------------------------------
planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Update the list
# Change the `queue` list IN PLACE using list methods, in this order:
#   1. add "Dev" to the end
#   2. put "Zed" at the very front
#   3. remove "Ben"
# Afterwards, queue should be:  ["Zed", "Ana", "Cara", "Dev"]
# (Don't just write queue = [...] - practise the methods!)
# -----------------------------------------------------------------------------
queue = ["Ana", "Ben", "Cara"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Score statistics
# Using built-in functions on `scores`, create:
#   total    -> the sum of all scores
#   highest  -> the biggest score
#   lowest   -> the smallest score
#   average  -> total divided by the number of scores (a float)
# -----------------------------------------------------------------------------
scores = [88, 92, 79, 93, 85]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Keep only the evens
# Use a for loop and the accumulator pattern to build a NEW list called
# `evens` containing only the even numbers from `numbers`, in their original
# order. Expected: [8, 12, 20, 14]
# Hint: a number is even when number % 2 == 0
# -----------------------------------------------------------------------------
numbers = [3, 8, 12, 5, 7, 20, 1, 14]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Sorted without changing the original
# Create:
#   temps_sorted -> the temperatures from lowest to highest
#   top_three    -> the three HIGHEST temperatures, highest first ([25, 22, 21])
# The original `temps` list must NOT change.
# -----------------------------------------------------------------------------
temps = [22, 19, 25, 18, 21]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Remove duplicates, keep order
# Build a list called `unique_visits` that contains each page from `visits`
# only once, in the order it was FIRST visited.
# Expected: ["home", "about", "blog", "contact"]
# -----------------------------------------------------------------------------
visits = ["home", "about", "home", "blog", "about", "contact"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Rotate a list
# Create `rotated`: the list `items` rotated to the RIGHT by `k` places.
# Rotating [1, 2, 3, 4, 5, 6] right by 2 gives [5, 6, 1, 2, 3, 4].
# Rules:
#   - `items` must not change
#   - k can be BIGGER than the length of the list (rotating by 6 is the same
#     as rotating by 0, so rotating by 8 is the same as rotating by 2)
#   - try to do it with slicing in one or two lines
# -----------------------------------------------------------------------------
items = [1, 2, 3, 4, 5, 6]
k = 8
# Write your code below this line 👇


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


def _need(name):
    """Return the variable called `name`, or fail with a friendly message."""
    assert name in globals(), f"create a variable called {name}"
    return globals()[name]


def _test_ex1():
    expected = ["milk", "eggs", "bread", "butter"]
    assert _need("shopping") == expected, f"shopping should be {expected}"


def _test_ex2():
    assert _need("first_planet") == "Mercury", "first_planet should be 'Mercury'"
    assert _need("last_planet") == "Jupiter", "last_planet should be 'Jupiter'"
    assert _need("middle_three") == ["Venus", "Earth", "Mars"], "middle_three should be ['Venus', 'Earth', 'Mars']"


def _test_ex3():
    expected = ["Zed", "Ana", "Cara", "Dev"]
    assert queue == expected, f"queue should be {expected}, got {queue}"


def _test_ex4():
    assert _need("total") == 437, "total should be 437"
    assert _need("highest") == 93, "highest should be 93"
    assert _need("lowest") == 79, "lowest should be 79"
    assert abs(_need("average") - 87.4) < 1e-9, "average should be 87.4"


def _test_ex5():
    assert _need("evens") == [8, 12, 20, 14], f"evens should be [8, 12, 20, 14], got {_need('evens')}"


def _test_ex6():
    assert _need("temps_sorted") == [18, 19, 21, 22, 25], "temps_sorted should be [18, 19, 21, 22, 25]"
    assert _need("top_three") == [25, 22, 21], "top_three should be [25, 22, 21]"
    assert temps == [22, 19, 25, 18, 21], "the original temps list must not change"


def _test_ex7():
    expected = ["home", "about", "blog", "contact"]
    assert _need("unique_visits") == expected, f"unique_visits should be {expected}"


def _test_ex8():
    assert _need("rotated") == [5, 6, 1, 2, 3, 4], f"rotated should be [5, 6, 1, 2, 3, 4], got {_need('rotated')}"
    assert items == [1, 2, 3, 4, 5, 6], "the original items list must not change"


if __name__ == "__main__":
    print("Day 09 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Make a shopping list", _test_ex1),
        _check("Exercise 2 - First, last and middle", _test_ex2),
        _check("Exercise 3 - Update the list", _test_ex3),
        _check("Exercise 4 - Score statistics", _test_ex4),
        _check("Exercise 5 - Keep only the evens", _test_ex5),
        _check("Exercise 6 - Sorted without changing the original", _test_ex6),
        _check("Exercise 7 - Remove duplicates, keep order", _test_ex7),
        _check("Exercise 8 - Rotate a list", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
