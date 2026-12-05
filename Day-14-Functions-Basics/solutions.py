"""
Day 14 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Greeting
# -----------------------------------------------------------------------------
def greet(name):
    """Return a greeting like 'Hello, Ana!' for the given name."""
    # Build the string with an f-string and RETURN it. If we printed it
    # instead, the caller would receive None and the check would fail.
    return f"Hello, {name}!"


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Rectangle area
# -----------------------------------------------------------------------------
def rectangle_area(width, height):
    """Return the area of a rectangle (width times height)."""
    return width * height   # parameters behave like normal variables inside


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Even or not?
# -----------------------------------------------------------------------------
def is_even(number):
    """Return True if `number` is even, otherwise False."""
    # The comparison already IS a True/False value, so return it directly.
    return number % 2 == 0

    # GOTCHA: beginners often write
    #     if number % 2 == 0:
    #         return True
    #     else:
    #         return False
    # It works, but it's four lines saying what one line already says.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Temperature converter
# -----------------------------------------------------------------------------
def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32

    # NOTE: / always produces a float, so celsius_to_fahrenheit(100) is 212.0.
    #       212.0 == 212 is True, so the check passes either way.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Letter grade
# -----------------------------------------------------------------------------
def letter_grade(score):
    """Return the letter grade for a score from 0 to 100, or 'invalid'."""
    # Guard clause: deal with bad input FIRST and leave early.
    if score < 0 or score > 100:
        return "invalid"
    # Each `return` ends the function, so we only need lower bounds: if we
    # reach the `>= 80` line, we already know the score is below 90.
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"

    # PRO VERSION: a chained comparison reads like maths:
    #     if not 0 <= score <= 100:
    #         return "invalid"
    # For many bands, a table + bisect avoids a long if-chain:
    #     import bisect
    #     return "FDCBA"[bisect.bisect([60, 70, 80, 90], score)]


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Smallest and largest
# -----------------------------------------------------------------------------
def min_max(numbers):
    """Return (smallest, largest) for a list of numbers, or None if empty."""
    if not numbers:              # an empty list is "falsy"
        return None
    smallest = numbers[0]        # start with the first item as the best guess
    largest = numbers[0]
    for n in numbers[1:]:        # compare against every OTHER item
        if n < smallest:
            smallest = n
        if n > largest:
            largest = n
    return smallest, largest     # packed into a tuple automatically

    # GOTCHA: starting with smallest = 0 would be wrong for all-negative or
    #         all-positive lists. Always start from a real item.
    # PRO VERSION: outside of this exercise, simply: return min(numbers), max(numbers)
    #              (two C-speed passes are faster than one Python-level loop).


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Palindrome checker
# -----------------------------------------------------------------------------
def is_palindrome(text):
    """Return True if `text` reads the same forwards and backwards."""
    # 1. Keep only letters/digits, lowercased: "A man, a plan" -> "amanaplan"
    #    (the part inside join() is a comprehension without square brackets -
    #    a "generator expression" from Day 13's Pro Corner)
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    # 2. A palindrome equals its own reverse.
    return cleaned == cleaned[::-1]

    # PRO VERSION: the "two pointers" technique compares from both ends and
    # stops at the first mismatch, using O(1) extra memory:
    #     left, right = 0, len(text) - 1
    #     while left < right:
    #         if not text[left].isalnum():
    #             left += 1
    #         elif not text[right].isalnum():
    #             right -= 1
    #         elif text[left].lower() != text[right].lower():
    #             return False
    #         else:
    #             left, right = left + 1, right - 1
    #     return True


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Apply a function n times
# -----------------------------------------------------------------------------
def apply_n_times(func, value, n):
    """Call `func` repeatedly, n times in total, and return the final result."""
    result = value
    for _ in range(n):           # `_` means "I don't need the loop counter"
        result = func(result)    # feed each result back in
    return result                # n = 0 -> the loop never runs -> value unchanged

    # WHY it works: `func` is just a variable that happens to hold a function.
    # Calling it with () runs whatever function the caller passed in -
    # double, str.upper, or anything else that takes one argument.
    # PRO VERSION: functools.reduce expresses "fold over n steps" in one line:
    #     from functools import reduce
    #     return reduce(lambda acc, _: func(acc), range(n), value)
    # The loop is clearer, which is why most Python developers prefer it.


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
    assert greet("Ana") == "Hello, Ana!", f"greet('Ana') should return 'Hello, Ana!', got {greet('Ana')!r}"
    assert greet("World") == "Hello, World!", "greet('World') should return 'Hello, World!'"


def _test_ex2():
    assert rectangle_area(3, 4) == 12, f"rectangle_area(3, 4) should be 12, got {rectangle_area(3, 4)!r}"
    assert rectangle_area(2.5, 2) == 5.0, "rectangle_area(2.5, 2) should be 5.0"


def _test_ex3():
    assert is_even(4) is True, f"is_even(4) should be True, got {is_even(4)!r}"
    assert is_even(7) is False, f"is_even(7) should be False, got {is_even(7)!r}"
    assert is_even(0) is True, "is_even(0) should be True (zero is even)"
    assert is_even(-2) is True, "is_even(-2) should be True"


def _test_ex4():
    assert celsius_to_fahrenheit(0) == 32, f"0 C should be 32 F, got {celsius_to_fahrenheit(0)!r}"
    assert celsius_to_fahrenheit(100) == 212, "100 C should be 212 F"
    assert celsius_to_fahrenheit(-40) == -40, "-40 C should be -40 F"
    assert abs(celsius_to_fahrenheit(37) - 98.6) < 1e-9, "37 C should be about 98.6 F"


def _test_ex5():
    cases = {95: "A", 90: "A", 100: "A", 85: "B", 80: "B", 75: "C", 65: "D", 60: "D",
             59: "F", 0: "F", 101: "invalid", -1: "invalid"}
    for score, expected in cases.items():
        got = letter_grade(score)
        assert got == expected, f"letter_grade({score}) should be {expected!r}, got {got!r}"


def _test_ex6():
    assert min_max([3, 1, 4, 1, 5]) == (1, 5), f"min_max([3, 1, 4, 1, 5]) should be (1, 5), got {min_max([3, 1, 4, 1, 5])!r}"
    assert min_max([7]) == (7, 7), "min_max([7]) should be (7, 7)"
    assert min_max([-2, -8, -5]) == (-8, -2), "min_max([-2, -8, -5]) should be (-8, -2)"
    assert min_max([]) is None, "min_max([]) should return None"


def _test_ex7():
    assert is_palindrome("racecar") is True, "'racecar' is a palindrome"
    assert is_palindrome("Racecar") is True, "ignore upper/lower case: 'Racecar' is a palindrome"
    assert is_palindrome("A man, a plan, a canal: Panama") is True, "ignore spaces and punctuation"
    assert is_palindrome("hello") is False, "'hello' is not a palindrome"
    assert is_palindrome("") is True, "an empty string counts as a palindrome"


def _test_ex8():
    def double(x):
        return x * 2

    assert apply_n_times(double, 1, 3) == 8, f"apply_n_times(double, 1, 3) should be 8, got {apply_n_times(double, 1, 3)!r}"
    assert apply_n_times(str.upper, "hi", 1) == "HI", "apply_n_times(str.upper, 'hi', 1) should be 'HI'"
    assert apply_n_times(double, 5, 0) == 5, "with n = 0, return the value unchanged"


if __name__ == "__main__":
    print("Day 14 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - greet", _test_ex1),
        _check("Exercise 2 - rectangle_area", _test_ex2),
        _check("Exercise 3 - is_even", _test_ex3),
        _check("Exercise 4 - celsius_to_fahrenheit", _test_ex4),
        _check("Exercise 5 - letter_grade", _test_ex5),
        _check("Exercise 6 - min_max", _test_ex6),
        _check("Exercise 7 - is_palindrome", _test_ex7),
        _check("Exercise 8 - apply_n_times", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
