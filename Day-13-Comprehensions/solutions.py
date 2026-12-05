"""
Day 13 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

from math import gcd   # used in Exercise 8

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Cubes
# -----------------------------------------------------------------------------
# [WHAT for NAME in WHERE]: n ** 3 for every n from 1 up to (not including) 7.
cubes = [n ** 3 for n in range(1, 7)]


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Shout the names
# -----------------------------------------------------------------------------
names = ["ana", "ben", "cara"]

shouted = [name.upper() + "!" for name in names]
# PRO VERSION: an f-string reads nicely too:  [f"{name.upper()}!" for name in names]


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Filter the passing scores
# -----------------------------------------------------------------------------
scores = [45, 78, 90, 52, 66, 30, 85]

passing = [s for s in scores if s >= 60]   # filter `if` goes at the END


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Word lengths dictionary
# -----------------------------------------------------------------------------
words = ["python", "is", "fun"]

word_lengths = {word: len(word) for word in words}   # key: value -> a dict


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Pass or fail labels
# -----------------------------------------------------------------------------
students = ["Ana", "Ben", "Cara", "Dev", "Eve", "Finn", "Gus"]

# `if ... else` CHOOSES a value, so it goes at the FRONT - every score gets a label.
results = ["pass" if s >= 60 else "fail" for s in scores]

# zip pairs each student with their label; unpack the pair into key and value.
report = {student: label for student, label in zip(students, results)}

# PRO VERSION: dict(zip(students, results)) builds the same dict without a
#              comprehension - zip already produces (key, value) pairs.
# GOTCHA: zip stops at the SHORTER input. In Python 3.10+, zip(..., strict=True)
#         raises an error if the lengths differ - great for catching bugs.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - First letters
# -----------------------------------------------------------------------------
cities = ["Lisbon", "london", "Lima", "Oslo", "oxford", "Paris"]

first_letters = {city[0].lower() for city in cities}   # set: duplicates vanish

count_by_letter = {
    letter: len([city for city in cities if city[0].lower() == letter])
    for letter in first_letters
}
# WHY: for every unique letter, build the list of matching cities and count it.
# PRO VERSION: that rescans `cities` once per letter (O(letters x cities)).
#              One pass with a Counter is O(cities):
#     from collections import Counter
#     count_by_letter = dict(Counter(city[0].lower() for city in cities))
# Or count without building throwaway lists:
#     sum(1 for city in cities if city[0].lower() == letter)


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Flatten and transpose
# -----------------------------------------------------------------------------
matrix = [[1, 2, 3], [4, 5, 6]]

# Outer loop FIRST, inner loop second - the same order as nested for loops.
flat = [n for row in matrix for n in row]

# For each column index i, collect item i from every row.
transposed = [[row[i] for row in matrix] for i in range(len(matrix[0]))]

# PRO VERSION: zip(*matrix) unpacks the rows as separate arguments to zip,
#              which then pairs up the columns:
#     transposed = [list(column) for column in zip(*matrix)]


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Pythagorean triples
# -----------------------------------------------------------------------------
# Starting b at a + 1 and c at b + 1 guarantees a < b < c, with no extra
# filtering and no duplicate triples like (4, 3, 5).
triples = [
    (a, b, c)
    for a in range(1, 21)
    for b in range(a + 1, 21)
    for c in range(b + 1, 21)
    if a * a + b * b == c * c
]

# A triple is primitive when gcd(a, b) == 1. Summing True values counts them,
# because True behaves like 1 and False like 0.
primitive_count = sum(gcd(a, b) == 1 for a, b, c in triples)

# PRO VERSION (bonus - efficiency): the brute force above tries ~1,140 (a, b, c)
# combinations. You don't need to SEARCH for c - compute it and check it's whole:
#     from math import isqrt
#     triples = [
#         (a, b, c)
#         for a in range(1, 21)
#         for b in range(a + 1, 21)
#         if (c := isqrt(a * a + b * b)) <= 20 and c * c == a * a + b * b
#     ]
# That's O(n^2) instead of O(n^3), and isqrt avoids float rounding errors.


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
    print("Day 13 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
