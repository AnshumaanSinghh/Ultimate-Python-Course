"""
Day 07 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Use a WHILE loop for every exercise today, and store each answer in a
VARIABLE with the exact name asked for.

If the program seems frozen, you've made an infinite loop: press Ctrl + C,
then check that your loop's condition can become False.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Countdown
#     countdown -> the string "5 4 3 2 1 Liftoff!"
# Build it with a while loop that counts down from start (don't type the
# numbers yourself). Hint: start with an empty string and use +=.
# -----------------------------------------------------------------------------
start = 5
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Sum from 1 to n
#     total -> 1 + 2 + 3 + ... + n   (5050 for n = 100)
# -----------------------------------------------------------------------------
n = 100
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Factorial
#     factorial -> k! = 1 * 2 * 3 * ... * k   (720 for k = 6)
# Careful: what should the accumulator start at for multiplication?
# -----------------------------------------------------------------------------
k = 6
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Count the digits
#     digit_count -> how many digits big_number has   (7)
# Rules: no str() or len()! Keep removing the last digit with // 10 and
# count how many times you can do it before the number reaches 0.
# -----------------------------------------------------------------------------
big_number = 9876543
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - First power of two above a limit
#     power_of_two -> the smallest power of 2 (1, 2, 4, 8, ...) that is
#                     GREATER than limit   (1024 for limit = 1000)
# -----------------------------------------------------------------------------
limit = 1000
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Sum of digits
#     digit_sum -> the sum of the digits of num   (4 + 0 + 9 + 6 = 19)
# Hint: num % 10 is the last digit, num // 10 removes it.
# -----------------------------------------------------------------------------
num = 4096
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Skip multiples with continue
#     skipped_sum -> the sum of the numbers 1..stop, SKIPPING multiples of 3
#                    (1 + 2 + 4 + 5 + 7 + 8 + 10 = 37 for stop = 10)
# You must use `continue` to skip them.
# -----------------------------------------------------------------------------
stop = 10
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Prime check with while...else
#     first_divisor -> the smallest divisor of candidate between 2 and
#                      candidate - 1, or None if there isn't one
#     is_prime      -> True if candidate is prime, otherwise False
# Rules: use break when you find a divisor, and the loop's `else` clause to
# handle "no divisor found".
# Bonus: you only need to test divisors up to the square root of candidate
# (divisor * divisor <= candidate). Why?
# -----------------------------------------------------------------------------
candidate = 221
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
    _expect("countdown", "5 4 3 2 1 Liftoff!")


def _test_ex2():
    _expect("total", 5050)


def _test_ex3():
    _expect("factorial", 720)


def _test_ex4():
    _expect("digit_count", 7)


def _test_ex5():
    _expect("power_of_two", 1024)


def _test_ex6():
    _expect("digit_sum", 19)


def _test_ex7():
    _expect("skipped_sum", 37)


def _test_ex8():
    _expect("first_divisor", 13)
    got = _get("is_prime")
    assert got is False, f"is_prime should be False (221 = 13 x 17), got {got!r}"


if __name__ == "__main__":
    print("Day 07 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Countdown", _test_ex1),
        _check("Exercise 2 - Sum from 1 to n", _test_ex2),
        _check("Exercise 3 - Factorial", _test_ex3),
        _check("Exercise 4 - Count the digits", _test_ex4),
        _check("Exercise 5 - First power of two above a limit", _test_ex5),
        _check("Exercise 6 - Sum of digits", _test_ex6),
        _check("Exercise 7 - Skip multiples with continue", _test_ex7),
        _check("Exercise 8 - Prime check with while...else", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
