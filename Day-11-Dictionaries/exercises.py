"""
Day 11 - Exercises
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
# Exercise 1 🟢 - Build a profile
# Create a dictionary called `profile` with these three key/value pairs:
#   "name" -> "Ana"      "age" -> 28      "city" -> "Lisbon"
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Safe lookups
# Using `capitals`, create:
#   japan_capital -> the capital of "Japan", using square brackets
#   spain_capital -> the capital of "Spain" using .get(), with the default
#                    "unknown" (Spain isn't in the dict, so this must not crash)
#   has_peru      -> True or False: is "Peru" a key in capitals? (use `in`)
# -----------------------------------------------------------------------------
capitals = {"France": "Paris", "Japan": "Tokyo", "Peru": "Lima"}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Update the menu
# Change the `menu` dictionary IN PLACE:
#   1. change the price of "coffee" to 2.75
#   2. add "juice" with the price 3.0
#   3. remove "tea"
# Afterwards: {"coffee": 2.75, "cake": 3.5, "juice": 3.0}
# -----------------------------------------------------------------------------
menu = {"coffee": 2.5, "tea": 2.0, "cake": 3.5}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Loop over items
# Loop over `stock` with .items() to create:
#   out_of_stock -> a list of the product names whose quantity is 0,
#                   in dictionary order  (["pears", "plums"])
#   total_items  -> the sum of all quantities (17)
# -----------------------------------------------------------------------------
stock = {"apples": 12, "pears": 0, "kiwis": 5, "plums": 0}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Count the letters
# Create a dictionary `letter_counts` that maps each letter in `word` to how
# many times it appears.
# Expected: {"m": 1, "i": 4, "s": 4, "p": 2}
# -----------------------------------------------------------------------------
word = "mississippi"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Group by length
# Create a dictionary `by_length` that maps a word LENGTH to a list of the
# animals with that length, in their original order.
# Expected: {3: ["cat", "dog", "ant"], 5: ["horse", "zebra"], 4: ["lion"]}
# -----------------------------------------------------------------------------
animals = ["cat", "horse", "dog", "zebra", "ant", "lion"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Nested data
# Using the nested `school` dictionary:
#   1. add "Dev" to the list of students in the "art" class (change it in place)
#   2. create `math_teacher` -> the teacher of the "math" class
#   3. create `student_count` -> the total number of students across ALL
#      classes (after adding Dev). Use a loop - don't just count by hand!
# -----------------------------------------------------------------------------
school = {
    "math": {"teacher": "Ms. Lee", "students": ["Ana", "Ben"]},
    "art": {"teacher": "Mr. Kim", "students": ["Cara"]},
}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Invert a dictionary
# `favourite_color` maps a person to their colour. Create:
#   people_by_color -> maps each colour to a LIST of the people who like it,
#                      in the original order:
#                      {"blue": ["Ana", "Cara"], "green": ["Ben", "Eve"], "red": ["Dev"]}
#   most_popular    -> the colour liked by the most people. If there's a tie,
#                      pick the colour that appears FIRST in people_by_color.
# -----------------------------------------------------------------------------
favourite_color = {"Ana": "blue", "Ben": "green", "Cara": "blue", "Dev": "red", "Eve": "green"}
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
    expected = {"name": "Ana", "age": 28, "city": "Lisbon"}
    assert _need("profile") == expected, f"profile should be {expected}"


def _test_ex2():
    assert _need("japan_capital") == "Tokyo", "japan_capital should be 'Tokyo'"
    assert _need("spain_capital") == "unknown", "spain_capital should be 'unknown' (use .get with a default)"
    assert _need("has_peru") is True, "has_peru should be True"


def _test_ex3():
    expected = {"coffee": 2.75, "cake": 3.5, "juice": 3.0}
    assert menu == expected, f"menu should be {expected}, got {menu}"


def _test_ex4():
    assert _need("out_of_stock") == ["pears", "plums"], "out_of_stock should be ['pears', 'plums']"
    assert _need("total_items") == 17, "total_items should be 17"


def _test_ex5():
    expected = {"m": 1, "i": 4, "s": 4, "p": 2}
    assert _need("letter_counts") == expected, f"letter_counts should be {expected}"


def _test_ex6():
    expected = {3: ["cat", "dog", "ant"], 5: ["horse", "zebra"], 4: ["lion"]}
    assert _need("by_length") == expected, f"by_length should be {expected}"


def _test_ex7():
    assert school["art"]["students"] == ["Cara", "Dev"], "add 'Dev' to school['art']['students']"
    assert _need("math_teacher") == "Ms. Lee", "math_teacher should be 'Ms. Lee'"
    assert _need("student_count") == 4, "student_count should be 4 (after adding Dev)"


def _test_ex8():
    expected = {"blue": ["Ana", "Cara"], "green": ["Ben", "Eve"], "red": ["Dev"]}
    assert _need("people_by_color") == expected, f"people_by_color should be {expected}"
    assert _need("most_popular") == "blue", "most_popular should be 'blue' (blue and green tie; blue comes first)"


if __name__ == "__main__":
    print("Day 11 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Build a profile", _test_ex1),
        _check("Exercise 2 - Safe lookups", _test_ex2),
        _check("Exercise 3 - Update the menu", _test_ex3),
        _check("Exercise 4 - Loop over items", _test_ex4),
        _check("Exercise 5 - Count the letters", _test_ex5),
        _check("Exercise 6 - Group by length", _test_ex6),
        _check("Exercise 7 - Nested data", _test_ex7),
        _check("Exercise 8 - Invert a dictionary", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
