"""
Day 05 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Introduce yourself
# -----------------------------------------------------------------------------
name = "Maya"
age = 28

# The f before the quote turns { } into "insert this value here".
# No str() is needed - f-strings convert numbers for you.
intro = f"My name is {name} and I am {age} years old."


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Rounding with .2f
# -----------------------------------------------------------------------------
pi = 3.14159265

# :.2f -> "fixed-point, 2 digits after the decimal point" (it rounds).
pi_text = f"Pi is roughly {pi:.2f}"

# NOTE: formatting only changes how the number LOOKS. pi itself is unchanged.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Expressions inside { }
# -----------------------------------------------------------------------------
apples = 3
price = 0.5

# The expression apples * price (1.5) is calculated first, then formatted
# with 2 decimals. The "$" is just a normal character outside the braces.
bill = f"{apples} apples cost ${apples * price:.2f}"


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Converting "user input"
# -----------------------------------------------------------------------------
user_input = "42"

number = int(user_input)                            # "42" (text) -> 42 (int)
next_number_message = f"The next number is {number + 1}"

# GOTCHA: f"{user_input + 1}" would crash: you can't add an int to a str.
# In a real program you'd write:   number = int(input("Pick a number: "))


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A table row
# -----------------------------------------------------------------------------
item = "Coffee"
qty = 2
cost = 3.5

#   {item:<10}    -> "Coffee" + 4 spaces  (left, width 10)
#   {qty:^5}      -> "  2  "              (centre, width 5)
#   {cost:>8.2f}  -> "    3.50"           (right, width 8, 2 decimals)
row = f"{item:<10}|{qty:^5}|{cost:>8.2f}"

# PRO TIP: keep column widths in constants (e.g. ITEM_W = 10) and nest them in
#          the spec - {item:<{ITEM_W}} - so every row of a table stays in sync.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Big numbers and percentages
# -----------------------------------------------------------------------------
population = 1428627663
growth = 0.0081

population_text = f"{population:,}"     # "," inserts thousands separators
growth_text = f"{growth:.2%}"           # % multiplies by 100 and adds the % sign

# PRO VERSION: for locale-specific separators (e.g. 1.428.627.663 in Germany)
# use the "n" type together with the locale module, or a library like babel.


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - A digital clock
# -----------------------------------------------------------------------------
hours = 7
minutes = 5
seconds = 9

# 02d -> whole number (d), at least 2 wide, padded with zeros (0).
clock = f"{hours:02d}:{minutes:02d}:{seconds:02d}"

# PRO VERSION: for real times use the datetime module (Day 24):
#     from datetime import time
#     time(7, 5, 9).strftime("%H:%M:%S")  ->  "07:05:09"


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Dynamic width and = debugging
# -----------------------------------------------------------------------------
label = "Total"
amount = 1234.5
width = 12

# {label:.<{width}}   -> fill ".", align left "<", width taken from the
#                        variable `width` (a NESTED replacement field)
# {amount:>10,.2f}    -> right-align in 10, comma separators, 2 decimals
receipt_line = f"{label:.<{width}}{amount:>10,.2f}"

# The = specifier writes the expression text, "=", then repr(value).
debug_text = f"{amount=}"

# PRO TIP: f"{amount = }" (with spaces) keeps the spaces: "amount = 1234.5".
#          f"{amount=:.2f}" combines it with a format spec: "amount=1234.50".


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
    _expect("intro", "My name is Maya and I am 28 years old.")


def _test_ex2():
    _expect("pi_text", "Pi is roughly 3.14")


def _test_ex3():
    _expect("bill", "3 apples cost $1.50")


def _test_ex4():
    got = _get("number")
    assert type(got) is int and got == 42, f"number should be the int 42, got {got!r}"
    _expect("next_number_message", "The next number is 43")


def _test_ex5():
    _expect("row", "Coffee    |  2  |    3.50")


def _test_ex6():
    _expect("population_text", "1,428,627,663")
    _expect("growth_text", "0.81%")


def _test_ex7():
    _expect("clock", "07:05:09")


def _test_ex8():
    _expect("receipt_line", "Total.......  1,234.50")
    _expect("debug_text", "amount=1234.5")


if __name__ == "__main__":
    print("Day 05 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Introduce yourself", _test_ex1),
        _check("Exercise 2 - Rounding with .2f", _test_ex2),
        _check("Exercise 3 - Expressions inside { }", _test_ex3),
        _check("Exercise 4 - Converting user input", _test_ex4),
        _check("Exercise 5 - A table row", _test_ex5),
        _check("Exercise 6 - Big numbers and percentages", _test_ex6),
        _check("Exercise 7 - A digital clock", _test_ex7),
        _check("Exercise 8 - Dynamic width and = debugging", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
