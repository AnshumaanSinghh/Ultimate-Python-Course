"""
Day 11 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Build a profile
# -----------------------------------------------------------------------------
profile = {"name": "Ana", "age": 28, "city": "Lisbon"}

# NOTE: keys are strings here, so they need quotes. The value 28 is a number.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Safe lookups
# -----------------------------------------------------------------------------
capitals = {"France": "Paris", "Japan": "Tokyo", "Peru": "Lima"}

japan_capital = capitals["Japan"]               # key definitely exists -> [] is fine
spain_capital = capitals.get("Spain", "unknown")  # missing key -> default, no crash
has_peru = "Peru" in capitals                   # `in` checks keys and gives True/False

# GOTCHA: capitals["Spain"] would raise KeyError and stop the program.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Update the menu
# -----------------------------------------------------------------------------
menu = {"coffee": 2.5, "tea": 2.0, "cake": 3.5}

menu["coffee"] = 2.75     # existing key -> value replaced (position unchanged)
menu["juice"] = 3.0       # new key -> added at the END
del menu["tea"]           # or: menu.pop("tea")

# NOTE: dict comparison (==) ignores order, but printing shows insertion order:
#       {'coffee': 2.75, 'cake': 3.5, 'juice': 3.0}


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Loop over items
# -----------------------------------------------------------------------------
stock = {"apples": 12, "pears": 0, "kiwis": 5, "plums": 0}

out_of_stock = []
total_items = 0
for product, quantity in stock.items():   # unpack each (key, value) pair
    total_items += quantity
    if quantity == 0:
        out_of_stock.append(product)

# PRO VERSION (Day 13 comprehensions + sum):
#     out_of_stock = [p for p, q in stock.items() if q == 0]
#     total_items = sum(stock.values())


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Count the letters
# -----------------------------------------------------------------------------
word = "mississippi"

letter_counts = {}
for letter in word:
    # get(letter, 0) is 0 the first time, otherwise the count so far.
    letter_counts[letter] = letter_counts.get(letter, 0) + 1

# PRO VERSION: collections.Counter is built for exactly this (Day 26):
#     from collections import Counter
#     letter_counts = dict(Counter(word))
#     Counter(word).most_common(2)  ->  [('i', 4), ('s', 4)]


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Group by length
# -----------------------------------------------------------------------------
animals = ["cat", "horse", "dog", "zebra", "ant", "lion"]

by_length = {}
for animal in animals:
    length = len(animal)
    if length not in by_length:      # first animal of this length?
        by_length[length] = []       # start a new, empty list
    by_length[length].append(animal)

# PRO VERSION 1: setdefault inserts the empty list only when needed:
#     by_length.setdefault(len(animal), []).append(animal)
# PRO VERSION 2: collections.defaultdict(list) creates missing lists for you:
#     from collections import defaultdict
#     groups = defaultdict(list)
#     for animal in animals:
#         groups[len(animal)].append(animal)


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Nested data
# -----------------------------------------------------------------------------
school = {
    "math": {"teacher": "Ms. Lee", "students": ["Ana", "Ben"]},
    "art": {"teacher": "Mr. Kim", "students": ["Cara"]},
}

school["art"]["students"].append("Dev")   # dict -> dict -> list, then append
math_teacher = school["math"]["teacher"]

student_count = 0
for class_info in school.values():        # we only need the inner dicts
    student_count += len(class_info["students"])

# PRO VERSION: sum(len(info["students"]) for info in school.values())


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Invert a dictionary
# -----------------------------------------------------------------------------
favourite_color = {"Ana": "blue", "Ben": "green", "Cara": "blue", "Dev": "red", "Eve": "green"}

# Part 1: values become keys. Several people can share a colour, so each new
# key holds a LIST (a plain {color: person} inversion would lose people!).
people_by_color = {}
for person, color in favourite_color.items():
    people_by_color.setdefault(color, []).append(person)

# Part 2: find the longest list. Using > (not >=) keeps the FIRST colour on a
# tie, because dicts remember insertion order.
most_popular = None
best_size = 0
for color, people in people_by_color.items():
    if len(people) > best_size:
        most_popular, best_size = color, len(people)

# PRO VERSION: max() returns the first maximal item, so this is one line
# (key functions and lambda: Day 17):
#     most_popular = max(people_by_color, key=lambda c: len(people_by_color[c]))
# GOTCHA: a "simple" inversion {v: k for k, v in d.items()} silently keeps
#         only the LAST person per colour - only safe when values are unique.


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
    expected = {"name": "Ana", "age": 28, "city": "Lisbon"}
    assert _need("profile") == expected, f"profile should be {expected}"


def _test_ex2():
    assert _need("japan_capital") == "Tokyo", "japan_capital should be 'Tokyo'"
    assert _need("spain_capital") == "unknown", "spain_capital should be 'unknown' (use .get with a default)"
    assert _need("has_peru") is True, "has_peru should be True"


def _test_ex3():
    expected = {"coffee": 2.75, "cake": 3.5, "juice": 3.0}
    assert menu == expected, f"menu should be {expected}, got {menu}"


def _test_ex4():
    assert _need("out_of_stock") == ["pears", "plums"], "out_of_stock should be ['pears', 'plums']"
    assert _need("total_items") == 17, "total_items should be 17"


def _test_ex5():
    expected = {"m": 1, "i": 4, "s": 4, "p": 2}
    assert _need("letter_counts") == expected, f"letter_counts should be {expected}"


def _test_ex6():
    expected = {3: ["cat", "dog", "ant"], 5: ["horse", "zebra"], 4: ["lion"]}
    assert _need("by_length") == expected, f"by_length should be {expected}"


def _test_ex7():
    assert school["art"]["students"] == ["Cara", "Dev"], "add 'Dev' to school['art']['students']"
    assert _need("math_teacher") == "Ms. Lee", "math_teacher should be 'Ms. Lee'"
    assert _need("student_count") == 4, "student_count should be 4 (after adding Dev)"


def _test_ex8():
    expected = {"blue": ["Ana", "Cara"], "green": ["Ben", "Eve"], "red": ["Dev"]}
    assert _need("people_by_color") == expected, f"people_by_color should be {expected}"
    assert _need("most_popular") == "blue", "most_popular should be 'blue' (blue and green tie; blue comes first)"


if __name__ == "__main__":
    print("Day 11 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Build a profile", _test_ex1),
        _check("Exercise 2 - Safe lookups", _test_ex2),
        _check("Exercise 3 - Update the menu", _test_ex3),
        _check("Exercise 4 - Loop over items", _test_ex4),
        _check("Exercise 5 - Count the letters", _test_ex5),
        _check("Exercise 6 - Group by length", _test_ex6),
        _check("Exercise 7 - Nested data", _test_ex7),
        _check("Exercise 8 - Invert a dictionary", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
