"""
Day 10 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Make some tuples
# -----------------------------------------------------------------------------
red = (255, 0, 0)
one_item = ("solo",)     # the trailing comma is what makes it a tuple

# GOTCHA: ("solo") is just the string "solo" in brackets - no tuple at all.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Unpack a record
# -----------------------------------------------------------------------------
book = ("Dune", "Frank Herbert", 1965)

title, author, year = book   # three names on the left, three items on the right


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Swap without a temp variable
# -----------------------------------------------------------------------------
left = "L"
right = "R"

left, right = right, left    # right side is packed into ("R", "L") FIRST, then unpacked

# WHY it works: Python evaluates the whole right-hand side before assigning
# anything, so neither value is lost.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - First and the rest
# -----------------------------------------------------------------------------
queue = ["Ana", "Ben", "Cara", "Dev"]

next_up, *waiting = queue    # *waiting soaks up everything after the first item

# NOTE: waiting is always a LIST, even if queue were a tuple.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Loop and unpack
# -----------------------------------------------------------------------------
inventory = [("apple", 3, 0.5), ("pear", 2, 0.75), ("melon", 1, 3.0)]

inventory_value = 0
item_names = []
for name, quantity, price in inventory:     # unpack each tuple as we loop
    inventory_value += quantity * price     # 1.5 + 1.5 + 3.0 = 6.0
    item_names.append(name)

# Unpacking in the for line is much clearer than item[0], item[1], item[2].
# PRO VERSION (Day 13 + Day 17 ideas):
#     inventory_value = sum(q * p for _, q, p in inventory)
#     item_names = [name for name, _, _ in inventory]


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - "Change" an immutable tuple
# -----------------------------------------------------------------------------
settings = ("dark", 14, "en")

updated_settings = settings[:1] + (16,) + settings[2:]
# settings[:1] -> ("dark",)   a slice of a tuple is a tuple
# (16,)        -> a one-item tuple (note the comma!)
# settings[2:] -> ("en",)
# + joins tuples into a brand-new tuple; `settings` is untouched.

# PRO VERSION: unpack, then rebuild - very readable for small records:
#     theme, _, language = settings
#     updated_settings = (theme, 16, language)
# For real records, a namedtuple has ._replace(size=16) built in (Day 26).


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Head, middle and tail
# -----------------------------------------------------------------------------
readings = (5, 9, 12, 15, 11, 7)

head, *body, tail = readings          # body = [9, 12, 15, 11]
body_average = sum(body) / len(body)  # 47 / 4 = 11.75


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Closest point to the origin
# -----------------------------------------------------------------------------
points = [(3, 4), (-1, 1), (0, -2), (5, 0), (1, -1)]

# Part 1: track the best so far. Comparing SQUARED distances gives the same
# ordering as real distances, and avoids slow, slightly imprecise square roots.
closest = points[0]
best_x, best_y = closest
best_distance = best_x * best_x + best_y * best_y
for x, y in points:
    distance = x * x + y * y
    if distance < best_distance:       # strictly LESS keeps the first on ties
        closest = (x, y)
        best_distance = distance

# Part 2: "decorate - sort - undecorate".
# Build (distance, position, point) tuples. Tuples compare item by item:
# first by distance, and if distances tie, by position - so ties keep their
# original order. The point itself is never compared.
decorated = []
for position, (x, y) in enumerate(points):
    decorated.append((x * x + y * y, position, (x, y)))
decorated.sort()
sorted_points = []
for _, _, point in decorated:
    sorted_points.append(point)

# PRO VERSION: Python's sort is STABLE and accepts a key function (Day 17),
# so the whole thing is two lines:
#     sorted_points = sorted(points, key=lambda p: p[0] ** 2 + p[1] ** 2)
#     closest = min(points, key=lambda p: p[0] ** 2 + p[1] ** 2)
# min() also returns the FIRST of several equal items.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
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


def _need(name):
    """Return the variable called `name`, or fail with a friendly message."""
    assert name in globals(), f"create a variable called {name}"
    return globals()[name]


def _test_ex1():
    assert _need("red") == (255, 0, 0), "red should be the tuple (255, 0, 0)"
    assert isinstance(_need("red"), tuple), "red should be a tuple, not a list"
    assert _need("one_item") == ("solo",), "one_item should be ('solo',) - did you forget the trailing comma?"


def _test_ex2():
    assert _need("title") == "Dune", "title should be 'Dune'"
    assert _need("author") == "Frank Herbert", "author should be 'Frank Herbert'"
    assert _need("year") == 1965, "year should be 1965"


def _test_ex3():
    assert (left, right) == ("R", "L"), f"after swapping, left should be 'R' and right 'L' (got {left!r}, {right!r})"


def _test_ex4():
    assert _need("next_up") == "Ana", "next_up should be 'Ana'"
    assert _need("waiting") == ["Ben", "Cara", "Dev"], "waiting should be ['Ben', 'Cara', 'Dev']"


def _test_ex5():
    assert abs(_need("inventory_value") - 6.0) < 1e-9, "inventory_value should be 6.0"
    assert _need("item_names") == ["apple", "pear", "melon"], "item_names should be ['apple', 'pear', 'melon']"


def _test_ex6():
    assert _need("updated_settings") == ("dark", 16, "en"), "updated_settings should be ('dark', 16, 'en')"
    assert isinstance(_need("updated_settings"), tuple), "updated_settings should be a tuple"
    assert settings == ("dark", 14, "en"), "the original settings tuple should not change"


def _test_ex7():
    assert _need("head") == 5, "head should be 5"
    assert _need("tail") == 7, "tail should be 7"
    assert _need("body") == [9, 12, 15, 11], "body should be [9, 12, 15, 11]"
    assert abs(_need("body_average") - 11.75) < 1e-9, "body_average should be 11.75"


def _test_ex8():
    assert _need("closest") == (-1, 1), f"closest should be (-1, 1), got {_need('closest')}"
    expected = [(-1, 1), (1, -1), (0, -2), (3, 4), (5, 0)]
    assert _need("sorted_points") == expected, f"sorted_points should be {expected}"


if __name__ == "__main__":
    print("Day 10 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Make some tuples", _test_ex1),
        _check("Exercise 2 - Unpack a record", _test_ex2),
        _check("Exercise 3 - Swap without a temp variable", _test_ex3),
        _check("Exercise 4 - First and the rest", _test_ex4),
        _check("Exercise 5 - Loop and unpack", _test_ex5),
        _check("Exercise 6 - 'Change' an immutable tuple", _test_ex6),
        _check("Exercise 7 - Head, middle and tail", _test_ex7),
        _check("Exercise 8 - Closest point to the origin", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
