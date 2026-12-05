"""
Day 09 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Make a shopping list
# -----------------------------------------------------------------------------
# Square brackets create a list; the items keep the order you write them in.
shopping = ["milk", "eggs", "bread", "butter"]


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - First, last and middle
# -----------------------------------------------------------------------------
planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter"]

first_planet = planets[0]      # index 0 is always the first item
last_planet = planets[-1]      # -1 is always the last item, whatever the length
middle_three = planets[1:4]    # start at 1, stop BEFORE 4 -> indexes 1, 2, 3

# PRO VERSION: planets[1:-1] means "everything except the first and last",
# which keeps working if the list grows or shrinks.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Update the list
# -----------------------------------------------------------------------------
queue = ["Ana", "Ben", "Cara"]

queue.append("Dev")       # ['Ana', 'Ben', 'Cara', 'Dev']
queue.insert(0, "Zed")    # ['Zed', 'Ana', 'Ben', 'Cara', 'Dev'] - insert BEFORE index 0
queue.remove("Ben")       # ['Zed', 'Ana', 'Cara', 'Dev'] - removes by VALUE

# GOTCHA: these methods change the list and return None, so never write
#         queue = queue.append("Dev")  - that would replace your list with None!


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Score statistics
# -----------------------------------------------------------------------------
scores = [88, 92, 79, 93, 85]

total = sum(scores)             # 437
highest = max(scores)           # 93
lowest = min(scores)            # 79
average = total / len(scores)   # / always gives a float: 87.4

# GOTCHA: if the list could be empty, len(scores) would be 0 and dividing would
#         raise ZeroDivisionError. Real code checks `if scores:` first.
# PRO VERSION: the statistics module does this (and more) for you:
#     import statistics
#     average = statistics.mean(scores)


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Keep only the evens
# -----------------------------------------------------------------------------
numbers = [3, 8, 12, 5, 7, 20, 1, 14]

evens = []                    # 1. start with an empty list
for number in numbers:        # 2. look at each number in turn
    if number % 2 == 0:       # 3. % gives the remainder - 0 means "even"
        evens.append(number)  # 4. keep it

# PRO VERSION: a list comprehension (Day 13) does the same in one line:
#     evens = [n for n in numbers if n % 2 == 0]


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Sorted without changing the original
# -----------------------------------------------------------------------------
temps = [22, 19, 25, 18, 21]

temps_sorted = sorted(temps)                 # NEW list, temps untouched
top_three = sorted(temps, reverse=True)[:3]  # sort high->low, then slice 3 items

# GOTCHA: temps.sort() would have changed the original list - not allowed here.
# PRO VERSION: for a "top k" from a HUGE list, heapq.nlargest(3, temps) is
#              faster than sorting everything: O(n log k) instead of O(n log n).


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Remove duplicates, keep order
# -----------------------------------------------------------------------------
visits = ["home", "about", "home", "blog", "about", "contact"]

unique_visits = []
for page in visits:
    if page not in unique_visits:   # only add pages we haven't seen yet
        unique_visits.append(page)

# PRO VERSION: `page not in unique_visits` scans the list each time, so this is
#              O(n^2). For big inputs, dictionaries keep insertion order and
#              have O(1) lookups (Day 11):
#     unique_visits = list(dict.fromkeys(visits))
# NOTE: list(set(visits)) also removes duplicates, but sets do NOT keep order.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Rotate a list
# -----------------------------------------------------------------------------
items = [1, 2, 3, 4, 5, 6]
k = 8

shift = k % len(items)                       # 8 % 6 = 2 - full turns don't matter
rotated = items[-shift:] + items[:-shift]    # last `shift` items, then the rest

# WHY it works for shift = 2:
#   items[-2:]  -> [5, 6]          (the last two)
#   items[:-2]  -> [1, 2, 3, 4]    (everything before them)
#   joined      -> [5, 6, 1, 2, 3, 4]
# GOTCHA: if shift were 0, items[-0:] is items[0:] (the WHOLE list) and
#         items[:-0] is items[:0] (EMPTY), so the result is still correct.
#         An empty `items` list would crash on % 0 - guard with `if items:`.
# PRO VERSION: collections.deque has a built-in O(k) rotate:
#     from collections import deque
#     d = deque(items); d.rotate(k); rotated = list(d)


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
    expected = ["milk", "eggs", "bread", "butter"]
    assert _need("shopping") == expected, f"shopping should be {expected}"


def _test_ex2():
    assert _need("first_planet") == "Mercury", "first_planet should be 'Mercury'"
    assert _need("last_planet") == "Jupiter", "last_planet should be 'Jupiter'"
    assert _need("middle_three") == ["Venus", "Earth", "Mars"], "middle_three should be ['Venus', 'Earth', 'Mars']"


def _test_ex3():
    expected = ["Zed", "Ana", "Cara", "Dev"]
    assert queue == expected, f"queue should be {expected}, got {queue}"


def _test_ex4():
    assert _need("total") == 437, "total should be 437"
    assert _need("highest") == 93, "highest should be 93"
    assert _need("lowest") == 79, "lowest should be 79"
    assert abs(_need("average") - 87.4) < 1e-9, "average should be 87.4"


def _test_ex5():
    assert _need("evens") == [8, 12, 20, 14], f"evens should be [8, 12, 20, 14], got {_need('evens')}"


def _test_ex6():
    assert _need("temps_sorted") == [18, 19, 21, 22, 25], "temps_sorted should be [18, 19, 21, 22, 25]"
    assert _need("top_three") == [25, 22, 21], "top_three should be [25, 22, 21]"
    assert temps == [22, 19, 25, 18, 21], "the original temps list must not change"


def _test_ex7():
    expected = ["home", "about", "blog", "contact"]
    assert _need("unique_visits") == expected, f"unique_visits should be {expected}"


def _test_ex8():
    assert _need("rotated") == [5, 6, 1, 2, 3, 4], f"rotated should be [5, 6, 1, 2, 3, 4], got {_need('rotated')}"
    assert items == [1, 2, 3, 4, 5, 6], "the original items list must not change"


if __name__ == "__main__":
    print("Day 09 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Make a shopping list", _test_ex1),
        _check("Exercise 2 - First, last and middle", _test_ex2),
        _check("Exercise 3 - Update the list", _test_ex3),
        _check("Exercise 4 - Score statistics", _test_ex4),
        _check("Exercise 5 - Keep only the evens", _test_ex5),
        _check("Exercise 6 - Sorted without changing the original", _test_ex6),
        _check("Exercise 7 - Remove duplicates, keep order", _test_ex7),
        _check("Exercise 8 - Rotate a list", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
