"""
Day 04 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Store each answer in a VARIABLE with the exact name asked for. Use indexing,
slicing and string methods - don't type the answers in by hand!

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Indexing
#     first_letter -> the first character of word   ("P")
#     last_letter  -> the last character, using a NEGATIVE index ("n")
#     third_letter -> the third character  ("t")  - careful, counting starts at 0!
# -----------------------------------------------------------------------------
word = "Python"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Slicing
#     first_four        -> the first 4 characters of language   ("Java")
#     last_six          -> the last 6 characters                ("Script")
#     reversed_language -> language backwards                   ("tpircSavaJ")
# -----------------------------------------------------------------------------
language = "JavaScript"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Clean up messy text
#     clean -> messy without the spaces at both ends, with only the first
#              letter in uppercase and the rest lowercase:  "Hello world"
# Hint: you can chain methods: text.method1().method2()
# -----------------------------------------------------------------------------
messy = "   hello WORLD   "
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Method explorer
#     title_case   -> sentence with Every Word Capitalised
#     count_the    -> how many times "the" appears in sentence  (2)
#     fox_position -> the index where "fox" starts in sentence  (16)
# -----------------------------------------------------------------------------
sentence = "the quick brown fox jumps over the lazy dog"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Safe file names
# Web servers dislike spaces and mixed-case extensions.
#     safe_filename -> filename with spaces replaced by "_" and everything
#                      lowercase:  "my_holiday_photo.jpg"
#     is_image      -> True if safe_filename ends with ".jpg"
# -----------------------------------------------------------------------------
filename = "my holiday photo.JPG"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Palindrome check
# A palindrome reads the same forwards and backwards (ignoring case).
#     is_palindrome -> True if candidate is a palindrome
# Hint: compare a lowercase version with its reverse using ==
# -----------------------------------------------------------------------------
candidate = "Racecar"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Initials
#     initials -> "A.L." for full_name
# Rules: don't type "A" or "L" yourself. Find the space with find(), then use
# indexing to grab the first letter of each name, and upper() them.
# -----------------------------------------------------------------------------
full_name = "ada lovelace"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Mask a card number
# Receipts show only the last 4 digits of a card.
#     last_four     -> the last 4 characters of card_number          ("1234")
#     masked        -> spaces removed, every digit except the last 4
#                      replaced by "*":   "************1234"
#                      (it must still work if card_number had a different
#                       length - so compute how many stars you need!)
#     masked_pretty -> keep the original spacing:  "**** **** **** 1234"
#                      (pro hint: str.maketrans() and translate() can turn
#                       every digit into "*" in one go)
# -----------------------------------------------------------------------------
card_number = "4111 1111 1111 1234"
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
    _expect("first_letter", "P")
    _expect("last_letter", "n")
    _expect("third_letter", "t")


def _test_ex2():
    _expect("first_four", "Java")
    _expect("last_six", "Script")
    _expect("reversed_language", "tpircSavaJ")


def _test_ex3():
    _expect("clean", "Hello world")


def _test_ex4():
    _expect("title_case", "The Quick Brown Fox Jumps Over The Lazy Dog")
    _expect("count_the", 2)
    _expect("fox_position", 16)


def _test_ex5():
    _expect("safe_filename", "my_holiday_photo.jpg")
    _expect("is_image", True)


def _test_ex6():
    _expect("is_palindrome", True)


def _test_ex7():
    _expect("initials", "A.L.")


def _test_ex8():
    _expect("last_four", "1234")
    _expect("masked", "************1234")
    _expect("masked_pretty", "**** **** **** 1234")


if __name__ == "__main__":
    print("Day 04 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Indexing", _test_ex1),
        _check("Exercise 2 - Slicing", _test_ex2),
        _check("Exercise 3 - Clean up messy text", _test_ex3),
        _check("Exercise 4 - Method explorer", _test_ex4),
        _check("Exercise 5 - Safe file names", _test_ex5),
        _check("Exercise 6 - Palindrome check", _test_ex6),
        _check("Exercise 7 - Initials", _test_ex7),
        _check("Exercise 8 - Mask a card number", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
