"""
Day 02 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - All about you
# -----------------------------------------------------------------------------
# The TYPE comes from how you write the value:
#   quotes -> str,  whole number -> int,  decimal point -> float,  True/False -> bool
name = "Ada"
age = 36
height = 1.65
is_student = False

# GOTCHA: age = "36" (with quotes) would be a str, and maths like age + 1 fails.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Type detective
# -----------------------------------------------------------------------------
value_a = 42
value_b = "42"
value_c = 42.0
value_d = True

# type() returns the type object itself (int, str, ...), which we can store
# in a variable just like any other value.
type_a = type(value_a)   # int
type_b = type(value_b)   # str   - the quotes make it text
type_c = type(value_c)   # float - the .0 makes it a float
type_d = type(value_d)   # bool

# PRO TIP: to CHECK a type in real code, prefer isinstance(value, int) - it also
#          accepts subclasses. (But note isinstance(True, int) is True, because
#          bool is a subclass of int!)


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Text to number
# -----------------------------------------------------------------------------
text_number = "123"

real_number = int(text_number)   # int() builds a NEW int from the text
doubled = real_number * 2        # 246 - real maths now works

# GOTCHA: text_number * 2 would give "123123" - multiplying a string REPEATS it.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Fix the variable names
# -----------------------------------------------------------------------------
# 2nd_place -> names can't start with a digit, so spell the number out.
second_place = "silver"
# my-score  -> "-" is the minus operator, so use an underscore instead.
my_score = 10
# class     -> a reserved keyword (used to create classes on Day 31).
class_name = "Python"

# PRO TIP: `import keyword; print(keyword.kwlist)` lists every reserved word.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Swap two variables
# -----------------------------------------------------------------------------
left = "L"
right = "R"

# Classic approach: park one value in a temporary variable so it isn't lost.
temp = left        # temp = "L"
left = right       # left = "R"   (without temp, "L" would now be gone forever)
right = temp       # right = "L"

# PRO VERSION: Python can swap in one line with tuple packing/unpacking (Day 10):
#     left, right = right, left
# The right side builds a pair ("R", "L") FIRST, then unpacks it into the names.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Truncate vs round
# -----------------------------------------------------------------------------
temperature = 36.6

truncated = int(temperature)     # 36 - int() simply drops everything after "."
rounded = round(temperature)     # 37 - round() goes to the NEAREST whole number

# PRO TIP: round() uses "banker's rounding" for exact halves: it rounds to the
#          nearest EVEN number. round(2.5) == 2 and round(3.5) == 4. This avoids
#          a statistical bias when rounding many values.


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Nothing yet
# -----------------------------------------------------------------------------
middle_name = None                    # None = "no value" (capital N, no quotes)
has_middle_name = bool(middle_name)   # None is "falsy", so this is False
zero_is_true = bool("0")              # True! Only the EMPTY string "" is False.

# PRO VERSION: When testing for None specifically, use `is`:
#     has_middle_name = middle_name is not None
# bool() would also treat "" (an empty name) as "no middle name", which may or
# may not be what you want. Be explicit about which case you mean.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Exact money maths
# -----------------------------------------------------------------------------
price_text = "19.99"
quantity_text = "3"

# float("19.99") * 100 is 1998.9999999999998 because 19.99 can't be stored
# exactly in binary. int() would TRUNCATE that to 1998 - a lost cent!
# round() goes to the nearest whole number instead: 1999.
price_cents = round(float(price_text) * 100)
quantity = int(quantity_text)
total_cents = price_cents * quantity          # 5997 - exact, because ints are exact

# To display it you'd divide back:  total_cents / 100 -> 59.97  (Day 5 shows
# how to format money nicely with f"{total_cents / 100:.2f}").

# PRO VERSION: the decimal module does exact base-10 arithmetic. Always build
# Decimals from STRINGS (Decimal(19.99) would copy the float's error):
from decimal import Decimal

exact_total = Decimal(price_text) * int(quantity_text)   # Decimal('59.97')
assert exact_total == Decimal("59.97")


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


def _test_ex1():
    assert type(_get("name")) is str and _get("name"), "name should be a non-empty string"
    assert type(_get("age")) is int, f"age should be an int (no quotes, no decimal point), got {type(_get('age')).__name__}"
    assert type(_get("height")) is float, f"height should be a float like 1.65, got {type(_get('height')).__name__}"
    assert type(_get("is_student")) is bool, "is_student should be True or False (no quotes)"


def _test_ex2():
    assert _get("type_a") is int, "type_a should be type(value_a), which is int"
    assert _get("type_b") is str, "type_b should be type(value_b) - quotes make it a str"
    assert _get("type_c") is float, "type_c should be type(value_c) - the .0 makes it a float"
    assert _get("type_d") is bool, "type_d should be type(value_d), which is bool"


def _test_ex3():
    real = _get("real_number")
    assert type(real) is int, f"real_number should be an int, got {type(real).__name__}"
    assert real == 123, f"real_number should be 123, got {real!r}"
    assert _get("doubled") == 246, f"doubled should be 246, got {_get('doubled')!r}"


def _test_ex4():
    assert _get("second_place") == "silver", "second_place should be 'silver'"
    assert _get("my_score") == 10, "my_score should be 10"
    assert _get("class_name") == "Python", "class_name should be 'Python'"


def _test_ex5():
    assert _get("left") == "R", f"left should now be 'R', got {_get('left')!r}"
    assert _get("right") == "L", f"right should now be 'L', got {_get('right')!r}"


def _test_ex6():
    assert _get("truncated") == 36, f"truncated should be 36, got {_get('truncated')!r}"
    assert _get("rounded") == 37, f"rounded should be 37, got {_get('rounded')!r}"
    assert type(_get("truncated")) is int and type(_get("rounded")) is int, "both should be ints"


def _test_ex7():
    assert "middle_name" in globals() and _get("middle_name") is None, "middle_name should be None"
    assert _get("has_middle_name") is False, "has_middle_name should be bool(middle_name), which is False"
    assert _get("zero_is_true") is True, "zero_is_true should be bool('0') - any non-empty string is True"


def _test_ex8():
    assert _get("price_cents") == 1999, f"price_cents should be 1999, got {_get('price_cents')!r} (did int() truncate 1998.99...?)"
    assert type(_get("price_cents")) is int, "price_cents should be an int"
    assert _get("quantity") == 3 and type(_get("quantity")) is int, "quantity should be the int 3"
    total = _get("total_cents")
    assert total == 5997 and type(total) is int, f"total_cents should be the int 5997, got {total!r}"


if __name__ == "__main__":
    print("Day 02 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - All about you", _test_ex1),
        _check("Exercise 2 - Type detective", _test_ex2),
        _check("Exercise 3 - Text to number", _test_ex3),
        _check("Exercise 4 - Fix the variable names", _test_ex4),
        _check("Exercise 5 - Swap two variables", _test_ex5),
        _check("Exercise 6 - Truncate vs round", _test_ex6),
        _check("Exercise 7 - Nothing yet", _test_ex7),
        _check("Exercise 8 - Exact money maths", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
