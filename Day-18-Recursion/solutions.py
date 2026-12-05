"""
Day 18 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

from functools import lru_cache


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Factorial
# -----------------------------------------------------------------------------
def factorial(n):
    """Return n! recursively."""
    if n <= 1:                    # base case covers both 0 and 1
        return 1
    return n * factorial(n - 1)   # n! = n * (n-1)!  -> n shrinks every call

# PRO VERSION: math.factorial(n) is implemented in C with a clever
# divide-and-conquer algorithm - always use it in real code.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Sum of digits
# -----------------------------------------------------------------------------
def sum_digits(n):
    """Return the sum of the digits of n."""
    if n < 10:                    # base case: a single digit is its own sum
        return n
    # last digit + digit sum of everything before it
    return n % 10 + sum_digits(n // 10)

# PRO VERSION (non-recursive, very readable):
#     return sum(int(d) for d in str(n))


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Reverse a string
# -----------------------------------------------------------------------------
def reverse_string(text):
    """Return text reversed, recursively."""
    if len(text) <= 1:            # "" and single characters are their own reverse
        return text
    # reverse("abc") = reverse("bc") + "a"
    return reverse_string(text[1:]) + text[0]

# PRO TIP: this is a teaching example only. Each text[1:] copies the string,
# making it O(n^2), and strings longer than ~1000 characters hit the
# recursion limit. Real code uses text[::-1] (fast, O(n)).


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Power without **
# -----------------------------------------------------------------------------
def power(base, exponent):
    """Return base ** exponent recursively."""
    if exponent == 0:             # anything to the power 0 is 1
        return 1
    return base * power(base, exponent - 1)

# PRO VERSION: "exponentiation by squaring" needs only O(log n) calls:
#     def power(base, exponent):
#         if exponent == 0:
#             return 1
#         half = power(base, exponent // 2)
#         return half * half if exponent % 2 == 0 else half * half * base
# power(2, 1000) then recurses ~10 times instead of 1000 (which would fail!).
# The built-in pow(base, exp, mod) uses this trick, plus modular arithmetic.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Flatten a nested list
# -----------------------------------------------------------------------------
def flatten(nested):
    """Return a flat list of every non-list item, in order."""
    result = []
    for item in nested:
        if isinstance(item, list):
            # A sub-list is the same problem, smaller: flatten it and add
            # all of its items (extend, not append!).
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

# PRO VERSION: a generator with `yield from` (Day 27) avoids building
# intermediate lists at every level:
#     def flatten(nested):
#         for item in nested:
#             if isinstance(item, list):
#                 yield from flatten(item)
#             else:
#                 yield item
# GOTCHA: if you generalise this to "any iterable", remember that strings are
# iterable and a 1-character string contains itself - infinite recursion!


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Recursive palindrome check
# -----------------------------------------------------------------------------
def is_palindrome(text):
    """True if text is a palindrome, ignoring case and punctuation."""
    # Step 1: clean ONCE, outside the recursion.
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return _is_palindrome_clean(cleaned)


def _is_palindrome_clean(s):
    if len(s) <= 1:               # base case: "" or one char is a palindrome
        return True
    if s[0] != s[-1]:             # outer characters differ -> not a palindrome
        return False
    return _is_palindrome_clean(s[1:-1])   # check the middle part

# WHY a helper: cleaning inside the recursive function would redo the work on
# every call. Splitting "prepare" from "recurse" is a common, useful pattern.
# PRO VERSION: compare indexes instead of slicing (no copies):
#     def check(s, lo, hi):
#         return lo >= hi or (s[lo] == s[hi] and check(s, lo + 1, hi - 1))
# ...and in production simply: cleaned == cleaned[::-1]


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Count grid paths (memoization)
# -----------------------------------------------------------------------------
@lru_cache(maxsize=None)
def _paths(rows, cols):
    if rows == 1 or cols == 1:    # a single row/column: only one way through
        return 1
    # The last move was either DOWN (from the cell above) or RIGHT (from the
    # cell to the left), so add the paths to both of those cells.
    return _paths(rows - 1, cols) + _paths(rows, cols - 1)


def count_paths(rows, cols):
    """Number of right/down paths through a rows x cols grid."""
    return _paths(rows, cols)

# WHY it's fast: without the cache, count_paths(18, 18) makes billions of
# calls, because the same sub-grids are recomputed over and over. With the
# cache there are only rows * cols distinct sub-problems (324 here).
# PRO VERSION: it's pure maths - you choose which (rows-1) of the
# (rows+cols-2) moves are DOWN:
#     import math
#     return math.comb(rows + cols - 2, rows - 1)
# PRO TIP: we cache a private helper rather than the public function so the
# public API stays a plain function (and the cache can be cleared/inspected
# via _paths.cache_info() without exposing it).


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - All permutations (backtracking)
# -----------------------------------------------------------------------------
def permutations(items):
    """Return every ordering of items as a list of lists."""
    if len(items) == 0:
        return [[]]               # exactly one way to order nothing
    result = []
    for index, first in enumerate(items):
        # Everything except the item we chose to put first:
        remaining = items[:index] + items[index + 1:]
        for rest in permutations(remaining):
            result.append([first] + rest)
    return result

# PRO VERSION: classic in-place backtracking - choose, explore, UN-choose -
# which avoids building many temporary lists:
#     def permutations(items):
#         result, current, used = [], [], [False] * len(items)
#         def backtrack():
#             if len(current) == len(items):
#                 result.append(current[:])      # copy the finished ordering
#                 return
#             for i, item in enumerate(items):
#                 if not used[i]:
#                     used[i] = True; current.append(item)
#                     backtrack()
#                     current.pop(); used[i] = False   # undo the choice
#         backtrack()
#         return result
# In real code: [list(p) for p in itertools.permutations(items)].
# There are n! results, so any algorithm is at least O(n * n!).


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
    print("Day 18 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
