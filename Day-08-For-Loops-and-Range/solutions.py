"""
Day 08 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Sum of even numbers
# -----------------------------------------------------------------------------
even_sum = 0
# Start at 2, step by 2 -> 2, 4, 6, ..., 50. The stop is 51 because the stop
# value is EXCLUDED (range(2, 50, 2) would miss 50).
for n in range(2, 51, 2):
    even_sum += n

# PRO VERSION: even_sum = sum(range(2, 51, 2))   - the loop runs in C.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Count the vowels
# -----------------------------------------------------------------------------
text = "Programming in Python is fun"

vowel_count = 0
for ch in text.lower():          # lowercase once, so "A" counts like "a"
    if ch in "aeiou":            # membership test against a string of vowels
        vowel_count += 1

# PRO VERSION: sum() counts True values, because True == 1 (Day 2):
#     vowel_count = sum(ch in "aeiou" for ch in text.lower())


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Times-table row
# -----------------------------------------------------------------------------
base = 7

times_row = ""
for i in range(1, 11):
    if times_row:                # not empty -> we already have a number, add a space first
        times_row += " "
    times_row += str(base * i)

# Another common approach: add a space after EVERY number, then strip() the
# final string:  times_row = times_row.strip()
# PRO VERSION: build a list and join it (Days 9 and 13):
#     times_row = " ".join(str(base * i) for i in range(1, 11))


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Star triangle
# -----------------------------------------------------------------------------
rows = 4

triangle = ""
for row in range(1, rows + 1):       # rows + 1 because the stop is excluded
    line = ""
    for _ in range(row):             # the inner loop runs `row` times
        line += "*"
    triangle += line
    if row < rows:                   # no "\n" after the very last line
        triangle += "\n"

# PRO VERSION: "\n".join("*" * row for row in range(1, rows + 1))


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Numbered letters with enumerate
# -----------------------------------------------------------------------------
letters = "abc"

numbered = ""
for position, letter in enumerate(letters, start=1):   # (1, "a"), (2, "b"), ...
    numbered += f"{position}:{letter} "
numbered = numbered.rstrip()     # remove the one trailing space

# PRO VERSION: " ".join(f"{i}:{ch}" for i, ch in enumerate(letters, start=1))


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Interleave two words with zip
# -----------------------------------------------------------------------------
word1 = "abc"
word2 = "xyz"

interleaved = ""
for a, b in zip(word1, word2):   # ("a", "x"), ("b", "y"), ("c", "z")
    interleaved += a + b

# GOTCHA: if the words had different lengths, zip would silently drop the extra
#         letters. itertools.zip_longest(word1, word2, fillvalue="") keeps them.


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - FizzBuzz
# -----------------------------------------------------------------------------
fizzbuzz = ""
for n in range(1, 16):
    # Check "both" FIRST - a multiple of 15 is also a multiple of 3 and of 5,
    # so if we tested 3 first, 15 would wrongly become just "Fizz".
    if n % 15 == 0:
        word = "FizzBuzz"
    elif n % 3 == 0:
        word = "Fizz"
    elif n % 5 == 0:
        word = "Buzz"
    else:
        word = str(n)
    fizzbuzz += word + " "
fizzbuzz = fizzbuzz.strip()

# PRO VERSION: build the word from parts, so adding a new rule (e.g. 7 -> "Bazz")
# is one more line instead of a new combination:
#     word = ("Fizz" if n % 3 == 0 else "") + ("Buzz" if n % 5 == 0 else "")
#     word = word or str(n)


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - First unique character
# -----------------------------------------------------------------------------
stream = "aabbcdde"
stream2 = "xxyyxx"

for ch in stream:
    if stream.count(ch) == 1:    # appears exactly once in the whole string
        first_unique = ch
        break                    # we want the FIRST one, so stop looking
else:                            # the loop finished with no break -> none found
    first_unique = None

for ch in stream2:
    if stream2.count(ch) == 1:
        first_unique_2 = ch
        break
else:
    first_unique_2 = None

# PRO VERSION: count() scans the whole string for every character, so this is
# O(n^2). For long streams, count everything ONCE with a dict or
# collections.Counter (Days 11 and 26), then scan again - O(n) in total:
#     from collections import Counter
#     counts = Counter(stream)
#     first_unique = next((ch for ch in stream if counts[ch] == 1), None)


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
    print("Day 08 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
