"""
Day 14 - Exercises
==================

How to work through this file
-----------------------------
1. Each exercise is a FUNCTION with a docstring describing what it should do.
2. Replace the line `pass  # TODO: write your code here` with your code.
   Most functions should END with a `return` statement!
3. Run the file:   python exercises.py
4. The self-check at the bottom tells you which exercises pass.
5. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Greeting
# -----------------------------------------------------------------------------
def greet(name):
    """Return a greeting like 'Hello, Ana!' for the given name.

    Return it - don't print it!

    >>> greet("Ana")
    'Hello, Ana!'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Rectangle area
# -----------------------------------------------------------------------------
def rectangle_area(width, height):
    """Return the area of a rectangle (width times height).

    >>> rectangle_area(3, 4)
    12
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Even or not?
# -----------------------------------------------------------------------------
def is_even(number):
    """Return True if `number` is even, otherwise False.

    >>> is_even(4)
    True
    >>> is_even(7)
    False
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Temperature converter
# -----------------------------------------------------------------------------
def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit.

    Formula: fahrenheit = celsius * 9 / 5 + 32

    >>> celsius_to_fahrenheit(100)
    212.0
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Letter grade
# -----------------------------------------------------------------------------
def letter_grade(score):
    """Return the letter grade for a score from 0 to 100.

    90-100 -> "A",  80-89 -> "B",  70-79 -> "C",  60-69 -> "D",  below 60 -> "F"
    Any score below 0 or above 100 -> "invalid"

    Tip: check for invalid scores FIRST and return early.

    >>> letter_grade(85)
    'B'
    >>> letter_grade(101)
    'invalid'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Smallest and largest
# -----------------------------------------------------------------------------
def min_max(numbers):
    """Return a tuple (smallest, largest) for a list of numbers.

    Rules:
      - Do NOT use the built-in min() or max() - use a loop.
      - If the list is empty, return None.

    >>> min_max([3, 1, 4, 1, 5])
    (1, 5)
    >>> min_max([]) is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Palindrome checker
# -----------------------------------------------------------------------------
def is_palindrome(text):
    """Return True if `text` reads the same forwards and backwards.

    Ignore upper/lower case and anything that isn't a letter or digit
    (spaces, commas, colons...). Hint: str.isalnum() and slicing [::-1].

    >>> is_palindrome("Racecar")
    True
    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    >>> is_palindrome("hello")
    False
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Apply a function n times
# -----------------------------------------------------------------------------
def apply_n_times(func, value, n):
    """Call `func` on `value`, then on the result, and so on - n times in total.
    Return the final result. If n is 0, return `value` unchanged.

    This works because functions are objects: `func` is a function passed
    in as an argument, and you call it like any other: func(something).

    >>> def double(x):
    ...     return x * 2
    >>> apply_n_times(double, 1, 3)    # double(double(double(1)))
    8
    >>> apply_n_times(str.upper, "hi", 1)
    'HI'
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
    print("Day 14 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
