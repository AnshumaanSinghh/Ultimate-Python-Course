"""
Day 10 - Exercises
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
# Exercise 1 🟢 - Make some tuples
# Create:
#   red       -> a tuple of three numbers: 255, 0, 0
#   one_item  -> a tuple containing just the string "solo"
#                (careful - a one-item tuple needs something special!)
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Unpack a record
# In ONE line, unpack `book` into three variables: title, author, year
# -----------------------------------------------------------------------------
book = ("Dune", "Frank Herbert", 1965)
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Swap without a temp variable
# Swap the values of `left` and `right` in ONE line, without a third variable.
# Afterwards left should be "R" and right should be "L".
# -----------------------------------------------------------------------------
left = "L"
right = "R"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - First and the rest
# Using ONE unpacking line with a star expression, create:
#   next_up  -> the first person in `queue` ("Ana")
#   waiting  -> a list of everyone else (["Ben", "Cara", "Dev"])
# -----------------------------------------------------------------------------
queue = ["Ana", "Ben", "Cara", "Dev"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Loop and unpack
# Each tuple in `inventory` is (name, quantity, price_each).
# Loop over it ONCE, unpacking each tuple, to create:
#   inventory_value -> the total value of all stock (quantity * price, added up)
#   item_names      -> a list of just the names, in order
# -----------------------------------------------------------------------------
inventory = [("apple", 3, 0.5), ("pear", 2, 0.75), ("melon", 1, 3.0)]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - "Change" an immutable tuple
# Tuples can't be changed - but you can build a NEW one.
# Create `updated_settings`: the same as `settings` but with the font size
# changed to 16  ->  ("dark", 16, "en")
# Build it FROM `settings` using indexing/slicing and + (don't retype "dark"
# or "en"). `settings` itself must stay the same.
# -----------------------------------------------------------------------------
settings = ("dark", 14, "en")
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Head, middle and tail
# Using ONE star-expression unpacking line, split `readings` into:
#   head  -> the first reading
#   body  -> a list of the readings in between
#   tail  -> the last reading
# Then create `body_average`: the average of the numbers in body.
# -----------------------------------------------------------------------------
readings = (5, 9, 12, 15, 11, 7)
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Closest point to the origin
# `points` holds (x, y) tuples. The distance of (x, y) from (0, 0) is
# (x*x + y*y) ** 0.5 - but to COMPARE distances you can skip the square root.
# Create:
#   closest        -> the point nearest to (0, 0). If two are equally close,
#                     keep the one that appears FIRST in the list.
#   sorted_points  -> all points ordered from nearest to farthest. Points with
#                     equal distance keep their original order.
# Hint for sorted_points: tuples compare item by item, so a list of
# (distance, position, point) tuples sorts exactly the way you need.
# -----------------------------------------------------------------------------
points = [(3, 4), (-1, 1), (0, -2), (5, 0), (1, -1)]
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
    assert _need("red") == (255, 0, 0), "red should be the tuple (255, 0, 0)"
    assert isinstance(_need("red"), tuple), "red should be a tuple, not a list"
    assert _need("one_item") == ("solo",), "one_item should be ('solo',) - did you forget the trailing comma?"


def _test_ex2():
    assert _need("title") == "Dune", "title should be 'Dune'"
    assert _need("author") == "Frank Herbert", "author should be 'Frank Herbert'"
    assert _need("year") == 1965, "year should be 1965"


def _test_ex3():
    assert (left, right) == ("R", "L"), f"after swapping, left should be 'R' and right 'L' (got {left!r}, {right!r})"


def _test_ex4():
    assert _need("next_up") == "Ana", "next_up should be 'Ana'"
    assert _need("waiting") == ["Ben", "Cara", "Dev"], "waiting should be ['Ben', 'Cara', 'Dev']"


def _test_ex5():
    assert abs(_need("inventory_value") - 6.0) < 1e-9, "inventory_value should be 6.0"
    assert _need("item_names") == ["apple", "pear", "melon"], "item_names should be ['apple', 'pear', 'melon']"


def _test_ex6():
    assert _need("updated_settings") == ("dark", 16, "en"), "updated_settings should be ('dark', 16, 'en')"
    assert isinstance(_need("updated_settings"), tuple), "updated_settings should be a tuple"
    assert settings == ("dark", 14, "en"), "the original settings tuple should not change"


def _test_ex7():
    assert _need("head") == 5, "head should be 5"
    assert _need("tail") == 7, "tail should be 7"
    assert _need("body") == [9, 12, 15, 11], "body should be [9, 12, 15, 11]"
    assert abs(_need("body_average") - 11.75) < 1e-9, "body_average should be 11.75"


def _test_ex8():
    assert _need("closest") == (-1, 1), f"closest should be (-1, 1), got {_need('closest')}"
    expected = [(-1, 1), (1, -1), (0, -2), (3, 4), (5, 0)]
    assert _need("sorted_points") == expected, f"sorted_points should be {expected}"


if __name__ == "__main__":
    print("Day 10 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Make some tuples", _test_ex1),
        _check("Exercise 2 - Unpack a record", _test_ex2),
        _check("Exercise 3 - Swap without a temp variable", _test_ex3),
        _check("Exercise 4 - First and the rest", _test_ex4),
        _check("Exercise 5 - Loop and unpack", _test_ex5),
        _check("Exercise 6 - 'Change' an immutable tuple", _test_ex6),
        _check("Exercise 7 - Head, middle and tail", _test_ex7),
        _check("Exercise 8 - Closest point to the origin", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
