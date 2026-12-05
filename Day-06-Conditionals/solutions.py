"""
Day 06 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Positive, negative or zero
# -----------------------------------------------------------------------------
number = -7

# Three outcomes -> if / elif / else. Exactly one branch runs.
if number > 0:
    sign = "positive"
elif number < 0:
    sign = "negative"
else:                 # not > 0 and not < 0, so it must be 0
    sign = "zero"


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Even or odd
# -----------------------------------------------------------------------------
value = 10

if value % 2 == 0:    # no remainder when dividing by 2 -> even
    parity = "even"
else:
    parity = "odd"

# PRO VERSION: a conditional expression fits a simple either/or on one line:
#     parity = "even" if value % 2 == 0 else "odd"


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Letter grades
# -----------------------------------------------------------------------------
score = 83

# Check from the HIGHEST threshold down. Because elif stops at the first
# match, "elif score >= 80" already implies score < 90 - no need for
# "80 <= score < 90".
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Guest greeting
# -----------------------------------------------------------------------------
username = ""

# A non-empty string is truthy, an empty one is falsy - so `if username`
# means "if a name was given".
greeting = f"Hello, {username}!" if username else "Hello, Guest!"

# PRO VERSION: `or` returns its first truthy operand (Day 3):
#     greeting = f"Hello, {username or 'Guest'}!"


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Leap year with if / elif
# -----------------------------------------------------------------------------
year = 1900

# Order matters: 400 is the most specific rule, then 100, then 4.
# If we checked "% 4" first, 1900 would wrongly count as a leap year.
if year % 400 == 0:
    is_leap = True
elif year % 100 == 0:
    is_leap = False
elif year % 4 == 0:
    is_leap = True
else:
    is_leap = False

# PRO VERSION: one boolean expression (Day 3), or the standard library:
#     is_leap = (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
#     import calendar; is_leap = calendar.isleap(year)


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Cinema ticket price
# -----------------------------------------------------------------------------
age = 70
is_member = True

# Step 1: work out the base price from the age bands (lowest first).
if age < 5:
    ticket_price = 0
elif age < 18:          # we already know age >= 5 here
    ticket_price = 8
elif age < 65:          # we already know age >= 18 here
    ticket_price = 15
else:
    ticket_price = 10

# Step 2: apply the member discount as a SEPARATE decision.
if is_member:
    ticket_price -= 2

# Step 3: never go below zero (a free under-5 ticket stays free).
if ticket_price < 0:
    ticket_price = 0

# PRO VERSION: max() picks the larger value, which clamps in one line:
#     ticket_price = max(ticket_price - (2 if is_member else 0), 0)
# Splitting a problem into small independent steps (base price, discount,
# clamp) keeps each rule easy to check and change.


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Text adventure with match
# -----------------------------------------------------------------------------
command = "N"

match command.lower():          # normalise so "N", "n" and "North" all work
    case "n" | "north":
        message = "You walk north."
    case "s" | "south":
        message = "You walk south."
    case "e" | "east":
        message = "You walk east."
    case "w" | "west":
        message = "You walk west."
    case "q" | "quit":
        message = "Goodbye!"
    case _:                     # the wildcard catches everything else
        message = "I don't understand that."

# PRO TIP: real input often has stray spaces - command.strip().lower() is safer.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - HTTP status categories
# -----------------------------------------------------------------------------
status = 404

match status:
    case 404:                           # literal pattern - checked FIRST
        category = "not found"
    case code if 200 <= code < 300:     # capture into `code`, then the guard tests it
        category = "success"
    case code if 300 <= code < 400:
        category = "redirect"
    case code if 400 <= code < 500:
        category = "client error"
    case code if 500 <= code < 600:
        category = "server error"
    case _:
        category = "unknown"

# Why 404 first? Cases are tried top to bottom and the first match wins.
# If the 400-499 guard came first, 404 would be labelled "client error".

# PRO VERSION: integer division turns the "hundreds" into a simple value:
#     match status // 100:
#         case 2: ...   case 3: ...   case 4: ...   case 5: ...
# (with the special 404 case handled before the match.)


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
    _expect("sign", "negative")


def _test_ex2():
    _expect("parity", "even")


def _test_ex3():
    _expect("grade", "B")


def _test_ex4():
    _expect("greeting", "Hello, Guest!")


def _test_ex5():
    got = _get("is_leap")
    assert got is False, f"is_leap should be False for 1900 (divisible by 100 but not 400), got {got!r}"


def _test_ex6():
    _expect("ticket_price", 8)


def _test_ex7():
    _expect("message", "You walk north.")


def _test_ex8():
    _expect("category", "not found")


if __name__ == "__main__":
    print("Day 06 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Positive, negative or zero", _test_ex1),
        _check("Exercise 2 - Even or odd", _test_ex2),
        _check("Exercise 3 - Letter grades", _test_ex3),
        _check("Exercise 4 - Guest greeting", _test_ex4),
        _check("Exercise 5 - Leap year", _test_ex5),
        _check("Exercise 6 - Cinema ticket price", _test_ex6),
        _check("Exercise 7 - Text adventure", _test_ex7),
        _check("Exercise 8 - HTTP status categories", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
