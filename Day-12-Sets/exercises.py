"""
Day 12 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Unique visitors
# Create:
#   unique_visitors -> a SET of the names in `visits` (no duplicates)
#   visitor_count   -> how many different people visited (3)
# -----------------------------------------------------------------------------
visits = ["ana", "ben", "ana", "cara", "ben"]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Add and discard
# Change `basket` IN PLACE with set methods, in this order:
#   1. add "milk"
#   2. add "apple" (it's already there - what happens?)
#   3. get rid of "cheese" WITHOUT crashing (it isn't in the basket)
#   4. get rid of "bread"
# Afterwards basket should be {"apple", "milk"}
# -----------------------------------------------------------------------------
basket = {"apple", "bread"}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Shared interests
# Using set operators, create:
#   both_like    -> hobbies that Ana AND Ben both have
#   either_likes -> every hobby that Ana OR Ben has
#   only_ana     -> hobbies Ana has that Ben doesn't
# -----------------------------------------------------------------------------
ana = {"chess", "hiking", "python", "music"}
ben = {"music", "python", "football"}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Club membership
# Create:
#   in_one_club_only -> people in exactly ONE of the two clubs (not both)
#   cara_in_both     -> True/False: is "Cara" in BOTH clubs?
# -----------------------------------------------------------------------------
chess_club = {"Ana", "Ben", "Cara"}
drama_club = {"Cara", "Dev", "Eve"}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Unique words, sorted
# Create:
#   unique_words -> a LIST of the different words in `text`, sorted A-Z
#                   (["and", "bat", "cat", "hat", "the"])
#   word_variety -> how many different words there are (5)
# Hint: .split() turns a sentence into a list of words.
# -----------------------------------------------------------------------------
text = "the cat and the hat and the bat"
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Missing numbers and repeats
# Raffle tickets numbered 1 to 10 were handed out; `tickets` lists the numbers
# that came back (some came back twice!). Create:
#   missing    -> a sorted LIST of numbers from 1 to 10 that never came back
#                 ([2, 5, 6, 8, 10])
#   duplicates -> a sorted LIST of numbers that came back more than once
#                 ([1, 7])
# Hint for duplicates: keep a set of numbers you've already "seen".
# -----------------------------------------------------------------------------
tickets = [3, 7, 1, 9, 4, 1, 7]
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Who is qualified?
# Each candidate maps to a SET of skills. Create:
#   qualified  -> a list of candidate names (in dictionary order) who have
#                 EVERY skill in `required`  (["Ana", "Cara"])
#   all_skills -> a set of every skill any candidate has
# Hint: a subset test answers "has every required skill?" in one go.
# -----------------------------------------------------------------------------
required = {"python", "git"}
candidates = {
    "Ana": {"python", "git", "sql"},
    "Ben": {"python", "java"},
    "Cara": {"git", "python"},
}
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Unique friend pairs
# Each tuple in `friendships` records that two people are friends. A pair
# might be recorded twice in either order, and ("Ana", "Ana") is a typo that
# should be ignored. Create:
#   unique_pairs -> a SET of frozensets, one per real friendship
#                   (so ("Ana", "Ben") and ("Ben", "Ana") count once)
#   friend_count -> a dict mapping each person to their number of DIFFERENT
#                   friends: {"Ana": 2, "Ben": 1, "Cara": 2, "Dev": 1}
# -----------------------------------------------------------------------------
friendships = [
    ("Ana", "Ben"),
    ("Ben", "Ana"),
    ("Cara", "Dev"),
    ("Ana", "Cara"),
    ("Dev", "Cara"),
    ("Ana", "Ana"),
]
# Write your code below this line 👇


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    assert _need("unique_visitors") == {"ana", "ben", "cara"}, "unique_visitors should be {'ana', 'ben', 'cara'}"
    assert isinstance(_need("unique_visitors"), set), "unique_visitors should be a set"
    assert _need("visitor_count") == 3, "visitor_count should be 3"


def _test_ex2():
    assert basket == {"apple", "milk"}, f"basket should be {{'apple', 'milk'}}, got {basket}"


def _test_ex3():
    assert _need("both_like") == {"music", "python"}, "both_like should be {'music', 'python'}"
    assert _need("either_likes") == {"chess", "hiking", "python", "music", "football"}, "either_likes should contain all 5 hobbies"
    assert _need("only_ana") == {"chess", "hiking"}, "only_ana should be {'chess', 'hiking'}"


def _test_ex4():
    assert _need("in_one_club_only") == {"Ana", "Ben", "Dev", "Eve"}, "in_one_club_only should be {'Ana', 'Ben', 'Dev', 'Eve'}"
    assert _need("cara_in_both") is True, "cara_in_both should be True"


def _test_ex5():
    assert _need("unique_words") == ["and", "bat", "cat", "hat", "the"], "unique_words should be ['and', 'bat', 'cat', 'hat', 'the']"
    assert _need("word_variety") == 5, "word_variety should be 5"


def _test_ex6():
    assert _need("missing") == [2, 5, 6, 8, 10], f"missing should be [2, 5, 6, 8, 10], got {_need('missing')}"
    assert _need("duplicates") == [1, 7], f"duplicates should be [1, 7], got {_need('duplicates')}"


def _test_ex7():
    assert _need("qualified") == ["Ana", "Cara"], f"qualified should be ['Ana', 'Cara'], got {_need('qualified')}"
    assert _need("all_skills") == {"python", "git", "sql", "java"}, "all_skills should be {'python', 'git', 'sql', 'java'}"


def _test_ex8():
    expected_pairs = {frozenset({"Ana", "Ben"}), frozenset({"Cara", "Dev"}), frozenset({"Ana", "Cara"})}
    assert _need("unique_pairs") == expected_pairs, "unique_pairs should hold 3 frozensets: Ana-Ben, Cara-Dev, Ana-Cara"
    expected_counts = {"Ana": 2, "Ben": 1, "Cara": 2, "Dev": 1}
    assert _need("friend_count") == expected_counts, f"friend_count should be {expected_counts}"


if __name__ == "__main__":
    print("Day 12 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Unique visitors", _test_ex1),
        _check("Exercise 2 - Add and discard", _test_ex2),
        _check("Exercise 3 - Shared interests", _test_ex3),
        _check("Exercise 4 - Club membership", _test_ex4),
        _check("Exercise 5 - Unique words, sorted", _test_ex5),
        _check("Exercise 6 - Missing numbers and repeats", _test_ex6),
        _check("Exercise 7 - Who is qualified?", _test_ex7),
        _check("Exercise 8 - Unique friend pairs", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
