"""
Day 13 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Today's rule: solve every exercise with a COMPREHENSION (one line each,
unless the exercise says otherwise). The self-check can't tell, but you can!

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Cubes
# Create `cubes`: a list of the cubes (n ** 3) of the numbers 1 to 6.
# Expected: [1, 8, 27, 64, 125, 216]
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Shout the names
# Create `shouted`: each name in UPPERCASE followed by "!".
# Expected: ["ANA!", "BEN!", "CARA!"]
# -----------------------------------------------------------------------------
names = ["ana", "ben", "cara"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Filter the passing scores
# Create `passing`: only the scores that are 60 or more, in order.
# Expected: [78, 90, 66, 85]
# -----------------------------------------------------------------------------
scores = [45, 78, 90, 52, 66, 30, 85]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Word lengths dictionary
# Create `word_lengths`: a dict comprehension mapping each word to its length.
# Expected: {"python": 6, "is": 2, "fun": 3}
# -----------------------------------------------------------------------------
words = ["python", "is", "fun"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Pass or fail labels
# Using `scores` from Exercise 3 and the `students` below, create:
#   results -> a list with "pass" for scores >= 60 and "fail" otherwise
#              (one label per score - nothing is removed!)
#   report  -> a dict mapping each student to their label
#              ({"Ana": "fail", "Ben": "pass", ...})
# Hint: zip() pairs students with results.
# -----------------------------------------------------------------------------
students = ["Ana", "Ben", "Cara", "Dev", "Eve", "Finn", "Gus"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - First letters
# Create:
#   first_letters   -> a SET of the lowercase first letters of the cities
#                      ({"l", "o", "p"})
#   count_by_letter -> a dict mapping each of those letters to how many cities
#                      start with it, ignoring case ({"l": 3, "o": 2, "p": 1})
# Hint: you can put a comprehension INSIDE another one, e.g. len([...]).
# -----------------------------------------------------------------------------
cities = ["Lisbon", "london", "Lima", "Oslo", "oxford", "Paris"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Flatten and transpose
# Create:
#   flat       -> all numbers from `matrix` in one list: [1, 2, 3, 4, 5, 6]
#   transposed -> rows turned into columns: [[1, 4], [2, 5], [3, 6]]
# -----------------------------------------------------------------------------
matrix = [[1, 2, 3], [4, 5, 6]]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Pythagorean triples
# A Pythagorean triple is three whole numbers with a*a + b*b == c*c.
# Create:
#   triples         -> a list of tuples (a, b, c) with a < b < c <= 20,
#                      ordered by a, then b. Use ONE comprehension with three
#                      `for` clauses. (The first one is (3, 4, 5).)
#   primitive_count -> how many of those triples are "primitive": a and b
#                      share no common factor except 1 (e.g. (3, 4, 5) is
#                      primitive but (6, 8, 10) isn't).
#                      Hint: `from math import gcd`; gcd(6, 8) == 2.
# Bonus: make it efficient - you don't need to try every c!
# -----------------------------------------------------------------------------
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
    assert _need("cubes") == [1, 8, 27, 64, 125, 216], "cubes should be [1, 8, 27, 64, 125, 216]"


def _test_ex2():
    assert _need("shouted") == ["ANA!", "BEN!", "CARA!"], "shouted should be ['ANA!', 'BEN!', 'CARA!']"


def _test_ex3():
    assert _need("passing") == [78, 90, 66, 85], "passing should be [78, 90, 66, 85]"


def _test_ex4():
    assert _need("word_lengths") == {"python": 6, "is": 2, "fun": 3}, "word_lengths should be {'python': 6, 'is': 2, 'fun': 3}"


def _test_ex5():
    expected = ["fail", "pass", "pass", "fail", "pass", "fail", "pass"]
    assert _need("results") == expected, f"results should be {expected}"
    expected_report = dict(zip(students, expected))
    assert _need("report") == expected_report, f"report should be {expected_report}"


def _test_ex6():
    assert _need("first_letters") == {"l", "o", "p"}, "first_letters should be {'l', 'o', 'p'}"
    assert _need("count_by_letter") == {"l": 3, "o": 2, "p": 1}, "count_by_letter should be {'l': 3, 'o': 2, 'p': 1}"


def _test_ex7():
    assert _need("flat") == [1, 2, 3, 4, 5, 6], "flat should be [1, 2, 3, 4, 5, 6]"
    assert _need("transposed") == [[1, 4], [2, 5], [3, 6]], "transposed should be [[1, 4], [2, 5], [3, 6]]"


def _test_ex8():
    expected = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (12, 16, 20)]
    assert _need("triples") == expected, f"triples should be {expected}"
    assert _need("primitive_count") == 3, "primitive_count should be 3: (3,4,5), (5,12,13), (8,15,17)"


if __name__ == "__main__":
    print("Day 13 - Self-check")
    print("-" * 40)
    results_ = [
        _check("Exercise 1 - Cubes", _test_ex1),
        _check("Exercise 2 - Shout the names", _test_ex2),
        _check("Exercise 3 - Filter the passing scores", _test_ex3),
        _check("Exercise 4 - Word lengths dictionary", _test_ex4),
        _check("Exercise 5 - Pass or fail labels", _test_ex5),
        _check("Exercise 6 - First letters", _test_ex6),
        _check("Exercise 7 - Flatten and transpose", _test_ex7),
        _check("Exercise 8 - Pythagorean triples", _test_ex8),
    ]
    passed = sum(results_)
    print("-" * 40)
    print(f"{passed}/{len(results_)} checks passed")
    if passed == len(results_):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
