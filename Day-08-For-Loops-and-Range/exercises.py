"""
Day 08 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Use FOR loops today, and store each answer in a VARIABLE with the exact
name asked for.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Sum of even numbers
#     even_sum -> 2 + 4 + 6 + ... + 50   (650)
# Use range() with a step instead of checking each number with %.
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Count the vowels
#     vowel_count -> how many vowels (a, e, i, o, u) are in text   (7)
# Make it work for uppercase vowels too (hint: .lower()).
# -----------------------------------------------------------------------------
text = "Programming in Python is fun"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Times-table row
#     times_row -> "7 14 21 28 35 42 49 56 63 70"
# The first 10 multiples of base, separated by single spaces - with NO extra
# space at the start or end!
# -----------------------------------------------------------------------------
base = 7
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Star triangle
#     triangle -> a string with `rows` lines; line 1 has 1 star, line 2 has 2...
#                 lines separated by "\n" (no "\n" after the last line):
#                 "*\n**\n***\n****"
# Use NESTED loops: an outer loop for the rows and an inner loop that adds
# one "*" at a time.
# -----------------------------------------------------------------------------
rows = 4
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Numbered letters with enumerate
#     numbered -> "1:a 2:b 3:c"   (use enumerate with start=1)
# -----------------------------------------------------------------------------
letters = "abc"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Interleave two words with zip
#     interleaved -> "axbycz"  (first letter of each, then second of each...)
# -----------------------------------------------------------------------------
word1 = "abc"
word2 = "xyz"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - FizzBuzz
#     fizzbuzz -> the numbers 1 to 15 separated by spaces, except:
#                 multiples of 3 -> "Fizz", multiples of 5 -> "Buzz",
#                 multiples of both -> "FizzBuzz"
#     "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz"
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - First unique character
#     first_unique   -> the first character in stream that appears only ONCE
#                       ("c" for "aabbcdde")
#     first_unique_2 -> the same for stream2, which has NO unique character,
#                       so the answer is None
# Use a for loop with break, and the loop's `else` to handle "none found".
# (Hint: str.count() tells you how many times a character appears.)
# -----------------------------------------------------------------------------
stream = "aabbcdde"
stream2 = "xxyyxx"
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
    _expect("even_sum", 650)


def _test_ex2():
    _expect("vowel_count", 7)


def _test_ex3():
    _expect("times_row", "7 14 21 28 35 42 49 56 63 70")


def _test_ex4():
    _expect("triangle", "*\n**\n***\n****")


def _test_ex5():
    _expect("numbered", "1:a 2:b 3:c")


def _test_ex6():
    _expect("interleaved", "axbycz")


def _test_ex7():
    _expect("fizzbuzz", "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz")


def _test_ex8():
    _expect("first_unique", "c")
    assert "first_unique_2" in globals(), "create a variable called first_unique_2"
    got = _get("first_unique_2")
    assert got is None, f"first_unique_2 should be None (no unique character), got {got!r}"


if __name__ == "__main__":
    print("Day 08 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Sum of even numbers", _test_ex1),
        _check("Exercise 2 - Count the vowels", _test_ex2),
        _check("Exercise 3 - Times-table row", _test_ex3),
        _check("Exercise 4 - Star triangle", _test_ex4),
        _check("Exercise 5 - Numbered letters", _test_ex5),
        _check("Exercise 6 - Interleave two words", _test_ex6),
        _check("Exercise 7 - FizzBuzz", _test_ex7),
        _check("Exercise 8 - First unique character", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
