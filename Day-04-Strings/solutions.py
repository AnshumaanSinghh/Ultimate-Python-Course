"""
Day 04 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Indexing
# -----------------------------------------------------------------------------
word = "Python"

first_letter = word[0]     # indexes start at 0, so the first character is [0]
last_letter = word[-1]     # -1 is ALWAYS the last character, whatever the length
third_letter = word[2]     # 1st -> [0], 2nd -> [1], 3rd -> [2]


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Slicing
# -----------------------------------------------------------------------------
language = "JavaScript"

first_four = language[:4]            # indexes 0, 1, 2, 3 (stop=4 is excluded)
last_six = language[-6:]             # start 6 from the end, go to the end
reversed_language = language[::-1]   # step -1 walks backwards through everything

# NOTE: language[4:] would also give "Script" here, but [-6:] says what we mean
#       ("the last six") and keeps working if the start of the text changes.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Clean up messy text
# -----------------------------------------------------------------------------
messy = "   hello WORLD   "

# strip() removes the outer spaces; capitalize() uppercases the first letter
# and LOWERCASES the rest. Each method returns a new string for the next one.
clean = messy.strip().capitalize()

# GOTCHA: the order matters! messy.capitalize().strip() gives "hello world",
#         because the first character was a SPACE when capitalize() ran.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Method explorer
# -----------------------------------------------------------------------------
sentence = "the quick brown fox jumps over the lazy dog"

title_case = sentence.title()          # capitalises the first letter of every word
count_the = sentence.count("the")      # counts non-overlapping occurrences
fox_position = sentence.find("fox")    # index of the first character of the match

# GOTCHA: count() matches substrings, not whole words. "there then".count("the")
#         is 2. You'll learn whole-word matching with regular expressions on Day 25.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Safe file names
# -----------------------------------------------------------------------------
filename = "my holiday photo.JPG"

safe_filename = filename.replace(" ", "_").lower()
is_image = safe_filename.endswith(".jpg")

# PRO VERSION: endswith() accepts a TUPLE of options (tuples: Day 10):
#     is_image = safe_filename.endswith((".jpg", ".jpeg", ".png"))


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Palindrome check
# -----------------------------------------------------------------------------
candidate = "Racecar"

lowered = candidate.lower()              # "racecar" - so "R" and "r" match
is_palindrome = lowered == lowered[::-1]

# PRO VERSION: casefold() is the most robust case-insensitive normaliser, and
# for phrases you'd also drop spaces and punctuation (with a loop or regex):
#     "A man, a plan, a canal: Panama" is a palindrome once cleaned.


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Initials
# -----------------------------------------------------------------------------
full_name = "ada lovelace"

space_index = full_name.find(" ")                  # 3
first_initial = full_name[0].upper()               # "A"
last_initial = full_name[space_index + 1].upper()  # the letter right AFTER the space
initials = first_initial + "." + last_initial + "."

# PRO VERSION: with split() (lists, Day 9) and a comprehension (Day 13) this
# works for any number of names:
#     initials = "".join(part[0].upper() + "." for part in full_name.split())


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Mask a card number
# -----------------------------------------------------------------------------
card_number = "4111 1111 1111 1234"

last_four = card_number[-4:]

# Remove the spaces, then build "*" repeated for every digit except the last 4.
digits = card_number.replace(" ", "")              # "4111111111111234"
masked = "*" * (len(digits) - 4) + digits[-4:]     # 12 stars + "1234"

# Keep the spacing: turn every DIGIT in the front part into "*" and leave the
# spaces alone. maketrans builds a "this character -> that character" table and
# translate applies it to every character in one pass.
star_table = str.maketrans("0123456789", "**********")
masked_pretty = card_number[:-4].translate(star_table) + last_four

# NOTE: A simpler (but less flexible) answer is "**** **** **** " + last_four.
#       It only works for this exact 16-digit layout, which is why we prefer
#       code that COMPUTES the result.
# PRO TIP: In real systems you would never even store full card numbers -
#          look up "PCI DSS" if you're curious.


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
    print("Day 04 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
