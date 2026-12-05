"""
Day 02 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Today's answers are stored in VARIABLES with the exact names asked for -
that's how the self-check finds them.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - All about you
# Create four variables:
#     name        -> your name as a string            e.g. "Ada"
#     age         -> your age as a whole number (int) e.g. 36
#     height      -> your height in metres (float)    e.g. 1.65
#     is_student  -> True or False (bool)
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Type detective
# Use type() to store the type of each value below in the matching variable:
#     type_a = the type of value_a     (don't type int yourself - use type()!)
#     type_b, type_c, type_d the same way
# -----------------------------------------------------------------------------
value_a = 42
value_b = "42"
value_c = 42.0
value_d = True
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Text to number
# A user typed their order quantity, so it arrived as TEXT.
#     real_number -> the int version of text_number (123)
#     doubled     -> real_number multiplied by 2   (246)
# -----------------------------------------------------------------------------
text_number = "123"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Fix the variable names
# These lines use INVALID names, so they're commented out. Write a fixed
# version of each with a valid snake_case name and the SAME value:
#     second_place, my_score, class_name
# -----------------------------------------------------------------------------
# 2nd_place = "silver"
# my-score = 10
# class = "Python"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Swap two variables
# Swap the values so that `left` ends up as "R" and `right` ends up as "L".
# Don't just type left = "R" - write code that would work for ANY values.
# Hint: you may need a third, temporary variable.
# -----------------------------------------------------------------------------
left = "L"
right = "R"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Truncate vs round
#     truncated -> temperature converted with int()   (chops the decimals)
#     rounded   -> temperature rounded with round()   (nearest whole number)
# -----------------------------------------------------------------------------
temperature = 36.6
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Nothing yet
#     middle_name      -> None (this person has no middle name)
#     has_middle_name  -> the bool() of middle_name (should come out False)
#     zero_is_true     -> the bool() of the STRING "0"  (surprise?)
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Exact money maths
# A shop sells an item for "19.99" and a customer buys "3" (both are TEXT).
# Floats can't store 19.99 exactly, so money is often handled in whole CENTS.
#     price_cents  -> the price as an int number of cents (1999)
#                     careful: int(19.99 * 100) gives 1998! Why? Try round().
#     quantity     -> the quantity as an int (3)
#     total_cents  -> price_cents * quantity, as an int (5997)
# -----------------------------------------------------------------------------
price_text = "19.99"
quantity_text = "3"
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
    print("Day 02 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
