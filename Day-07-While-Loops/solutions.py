"""
Day 07 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Countdown
# -----------------------------------------------------------------------------
start = 5

countdown = ""                    # accumulator: start with an empty string
current = start                   # a separate counter, so `start` stays unchanged
while current > 0:
    countdown += f"{current} "    # "5 ", then "5 4 ", ... (each number + a space)
    current -= 1                  # move towards current > 0 becoming False
countdown += "Liftoff!"           # the trailing space before this is exactly right

# PRO VERSION: with range() and join() (Days 8 and 9) this becomes:
#     countdown = " ".join(str(i) for i in range(start, 0, -1)) + " Liftoff!"


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Sum from 1 to n
# -----------------------------------------------------------------------------
n = 100

total = 0           # accumulator for a sum starts at 0
number = 1          # counter
while number <= n:  # <= so that n itself is included
    total += number
    number += 1

# PRO VERSION: Gauss's formula is O(1): total = n * (n + 1) // 2
#              and the idiomatic loop version is: total = sum(range(1, n + 1))


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Factorial
# -----------------------------------------------------------------------------
k = 6

factorial = 1       # accumulator for a PRODUCT starts at 1 (0 would wipe it out)
step = 2            # multiplying by 1 changes nothing, so we can start at 2
while step <= k:
    factorial *= step
    step += 1

# PRO VERSION: import math; math.factorial(k)  - implemented in C and much
# faster for big k.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Count the digits
# -----------------------------------------------------------------------------
big_number = 9876543

digit_count = 0
remaining = big_number        # work on a copy so big_number keeps its value
while remaining > 0:
    remaining //= 10          # chop off the last digit: 9876543 -> 987654 -> ...
    digit_count += 1          # count each chop

# GOTCHA: for 0 this gives 0 digits (the loop never runs) - a real program
#         would special-case it. len(str(abs(big_number))) handles 0 and
#         negatives, and is the PRO VERSION most people would write.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - First power of two above a limit
# -----------------------------------------------------------------------------
limit = 1000

power_of_two = 1                  # 2 to the power 0
while power_of_two <= limit:      # keep doubling while we're NOT above the limit
    power_of_two *= 2

# PRO VERSION: bit tricks - 1 << limit.bit_length() gives the same result for
# positive limits (1000 needs 10 bits, and 1 << 10 == 1024).


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Sum of digits
# -----------------------------------------------------------------------------
num = 4096

digit_sum = 0
remaining = num
while remaining > 0:
    digit_sum += remaining % 10   # add the last digit
    remaining //= 10              # then remove it

# PRO VERSION: digit_sum, remaining = digit_sum + remaining % 10, remaining // 10
# or divmod(remaining, 10) to get both parts in one call. A string-based version
# (Day 13) is: sum(int(d) for d in str(num)).


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Skip multiples with continue
# -----------------------------------------------------------------------------
stop = 10

skipped_sum = 0
number = 0
while number < stop:
    number += 1               # update the counter BEFORE any continue...
    if number % 3 == 0:
        continue              # ...otherwise this would loop forever on 3
    skipped_sum += number

# NOTE: Without `continue` you'd write `if number % 3 != 0: skipped_sum += number`.
#       Both are fine. `continue` shines when there's a lot of code after the check.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Prime check with while...else
# -----------------------------------------------------------------------------
candidate = 221

divisor = 2
first_divisor = None
# Only test up to the square root: if candidate = a * b and both a and b were
# bigger than its square root, their product would be bigger than candidate.
while divisor * divisor <= candidate:
    if candidate % divisor == 0:
        first_divisor = divisor
        is_prime = False
        break                     # found one - no need to keep looking
    divisor += 1
else:                             # runs only if the loop ended WITHOUT break
    is_prime = candidate >= 2     # 0 and 1 are not prime

# The square-root bound turns ~220 checks into ~14. For n = 1,000,003 that's
# 1,000 checks instead of a million.

# PRO TIP: Python 3.8+ has math.isqrt(n), an exact integer square root:
#     while divisor <= math.isqrt(candidate): ...
# For many primes at once, use the Sieve of Eratosthenes.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 07 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
