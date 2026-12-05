"""
Day 18 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Every exercise here must be solved WITH RECURSION (the function calls itself)
- no for/while loops, except where the exercise says loops are allowed.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

from functools import lru_cache   # handy for Exercise 7


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Factorial
# -----------------------------------------------------------------------------
def factorial(n):
    """Return n! recursively. 0! and 1! are both 1.

    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Sum of digits
# -----------------------------------------------------------------------------
def sum_digits(n):
    """Return the sum of the digits of a non-negative integer, recursively.

    Hint: n % 10 is the last digit, n // 10 drops the last digit.

    >>> sum_digits(1234)
    10
    >>> sum_digits(7)
    7
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Reverse a string
# -----------------------------------------------------------------------------
def reverse_string(text):
    """Return text reversed, using recursion (no slicing with [::-1]!).

    Hint: the reverse of "abc" is the reverse of "bc" followed by "a".

    >>> reverse_string("hello")
    'olleh'
    >>> reverse_string("")
    ''
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Power without **
# -----------------------------------------------------------------------------
def power(base, exponent):
    """Return base raised to a non-negative integer exponent, recursively,
    without using ** or pow().

    >>> power(2, 10)
    1024
    >>> power(5, 0)
    1
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Flatten a nested list
# -----------------------------------------------------------------------------
def flatten(nested):
    """Return a flat list of every non-list item in `nested`, in order,
    no matter how deeply the lists are nested. (A loop over the items of ONE
    list is allowed; recurse into sub-lists.)

    >>> flatten([1, [2, [3, [4]], 5], [], [[6]]])
    [1, 2, 3, 4, 5, 6]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Recursive palindrome check
# -----------------------------------------------------------------------------
def is_palindrome(text):
    """Return True if text reads the same forwards and backwards, IGNORING
    upper/lower case and any character that isn't a letter or digit.

    Hint: clean the text first (a helper or a comprehension is fine), then
    compare the first and last characters and recurse on the middle.

    >>> is_palindrome("Racecar")
    True
    >>> is_palindrome("A man, a plan, a canal: Panama!")
    True
    >>> is_palindrome("Python")
    False
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Count grid paths (memoization)
# -----------------------------------------------------------------------------
def count_paths(rows, cols):
    """A robot starts at the top-left cell of a rows x cols grid and may only
    move RIGHT or DOWN. Return how many different paths reach the
    bottom-right cell.

    - A grid with 1 row or 1 column has exactly 1 path.
    - Otherwise: paths(r, c) = paths(r - 1, c) + paths(r, c - 1)

    The self-check calls count_paths(18, 18), which takes forever without
    memoization - use lru_cache (on a helper function) or a dict.

    >>> count_paths(2, 2)
    2
    >>> count_paths(3, 3)
    6
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - All permutations (backtracking)
# -----------------------------------------------------------------------------
def permutations(items):
    """Return a list of every ordering of `items` (each ordering is a list).
    Do it recursively - don't use itertools.

    Hint: for each item, put it first, then append every permutation of the
    REMAINING items. The permutations of an empty list is [[]].

    >>> permutations([1, 2, 3])
    [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    """
    pass  # TODO: write your code here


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


def _test_ex1():
    expected = {0: 1, 1: 1, 5: 120, 10: 3628800}
    for n, value in expected.items():
        assert factorial(n) == value, f"factorial({n}) should be {value}, got {factorial(n)!r}"


def _test_ex2():
    assert sum_digits(1234) == 10, f"sum_digits(1234) should be 10, got {sum_digits(1234)!r}"
    assert sum_digits(7) == 7, "sum_digits(7) should be 7"
    assert sum_digits(0) == 0, "sum_digits(0) should be 0"
    assert sum_digits(99999) == 45, "sum_digits(99999) should be 45"


def _test_ex3():
    assert reverse_string("hello") == "olleh", f"expected 'olleh', got {reverse_string('hello')!r}"
    assert reverse_string("") == "", "reversing '' should give ''"
    assert reverse_string("a") == "a", "reversing 'a' should give 'a'"


def _test_ex4():
    assert power(2, 10) == 1024, f"power(2, 10) should be 1024, got {power(2, 10)!r}"
    assert power(5, 0) == 1, "power(5, 0) should be 1"
    assert power(3, 4) == 81, "power(3, 4) should be 81"


def _test_ex5():
    got = flatten([1, [2, [3, [4]], 5], [], [[6]]])
    assert got == [1, 2, 3, 4, 5, 6], f"expected [1, 2, 3, 4, 5, 6], got {got}"
    assert flatten([]) == [], "flatten([]) should be []"
    assert flatten(["a", ["b"]]) == ["a", "b"], "strings should be kept as single items"


def _test_ex6():
    cases = {
        "Racecar": True,
        "A man, a plan, a canal: Panama!": True,
        "Python": False,
        "": True,
        "No 'x' in Nixon": True,
        "ab": False,
    }
    for text, expected in cases.items():
        got = is_palindrome(text)
        assert got is expected, f"is_palindrome({text!r}) should be {expected}, got {got!r}"


def _test_ex7():
    assert count_paths(1, 5) == 1, "a single row has exactly 1 path"
    assert count_paths(2, 2) == 2, f"count_paths(2, 2) should be 2, got {count_paths(2, 2)!r}"
    assert count_paths(3, 3) == 6, f"count_paths(3, 3) should be 6, got {count_paths(3, 3)!r}"
    assert count_paths(3, 7) == 28, "count_paths(3, 7) should be 28"
    assert count_paths(18, 18) == 2333606220, "count_paths(18, 18) should be 2333606220 (memoize it!)"


def _test_ex8():
    got = permutations([1, 2, 3])
    expected = [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
    assert got == expected, f"expected {expected}, got {got}"
    assert permutations([]) == [[]], "the permutations of [] should be [[]]"
    assert len(permutations(list("abcde"))) == 120, "5 items have 5! = 120 orderings"


if __name__ == "__main__":
    print("Day 18 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Factorial", _test_ex1),
        _check("Exercise 2 - Sum of digits", _test_ex2),
        _check("Exercise 3 - Reverse a string", _test_ex3),
        _check("Exercise 4 - Power without **", _test_ex4),
        _check("Exercise 5 - Flatten a nested list", _test_ex5),
        _check("Exercise 6 - Recursive palindrome", _test_ex6),
        _check("Exercise 7 - Count grid paths", _test_ex7),
        _check("Exercise 8 - All permutations", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
