"""
Day 12 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Unique visitors
# -----------------------------------------------------------------------------
visits = ["ana", "ben", "ana", "cara", "ben"]

unique_visitors = set(visits)          # duplicates are dropped automatically
visitor_count = len(unique_visitors)   # 3


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Add and discard
# -----------------------------------------------------------------------------
basket = {"apple", "bread"}

basket.add("milk")
basket.add("apple")        # already present -> nothing changes, no error
basket.discard("cheese")   # discard() is silent when the item is missing
basket.remove("bread")     # remove() is fine here because bread IS present

# GOTCHA: basket.remove("cheese") would raise KeyError and crash.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Shared interests
# -----------------------------------------------------------------------------
ana = {"chess", "hiking", "python", "music"}
ben = {"music", "python", "football"}

both_like = ana & ben       # intersection: in BOTH
either_likes = ana | ben    # union: in EITHER
only_ana = ana - ben        # difference: in ana but NOT in ben

# NOTE: difference is not symmetric: ben - ana would give {'football'}.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Club membership
# -----------------------------------------------------------------------------
chess_club = {"Ana", "Ben", "Cara"}
drama_club = {"Cara", "Dev", "Eve"}

in_one_club_only = chess_club ^ drama_club   # symmetric difference
cara_in_both = "Cara" in (chess_club & drama_club)

# PRO VERSION: no need to build the intersection for a single name:
#     cara_in_both = "Cara" in chess_club and "Cara" in drama_club


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Unique words, sorted
# -----------------------------------------------------------------------------
text = "the cat and the hat and the bat"

unique_words = sorted(set(text.split()))   # split -> set (dedupe) -> sorted list
word_variety = len(unique_words)

# WHY sorted(): sets have no order, and sorted() always returns a LIST.
# GOTCHA: set(text) without .split() would give a set of CHARACTERS.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Missing numbers and repeats
# -----------------------------------------------------------------------------
tickets = [3, 7, 1, 9, 4, 1, 7]

all_numbers = set(range(1, 11))              # {1, 2, ..., 10}
missing = sorted(all_numbers - set(tickets))  # everything that never came back

seen = set()
repeated = set()             # a set, so a number seen 3 times is listed once
for number in tickets:
    if number in seen:       # O(1) check
        repeated.add(number)
    else:
        seen.add(number)
duplicates = sorted(repeated)

# PRO VERSION: collections.Counter (Day 26) counts everything in one pass:
#     from collections import Counter
#     duplicates = sorted(n for n, c in Counter(tickets).items() if c > 1)


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Who is qualified?
# -----------------------------------------------------------------------------
required = {"python", "git"}
candidates = {
    "Ana": {"python", "git", "sql"},
    "Ben": {"python", "java"},
    "Cara": {"git", "python"},
}

qualified = []
all_skills = set()
for name, skills in candidates.items():
    if required <= skills:     # subset: every required skill is in skills
        qualified.append(name)
    all_skills |= skills       # union in place: add this person's skills

# PRO VERSION:
#     qualified = [n for n, s in candidates.items() if required.issubset(s)]
#     all_skills = set().union(*candidates.values())


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Unique friend pairs
# -----------------------------------------------------------------------------
friendships = [
    ("Ana", "Ben"),
    ("Ben", "Ana"),
    ("Cara", "Dev"),
    ("Ana", "Cara"),
    ("Dev", "Cara"),
    ("Ana", "Ana"),
]

# A friendship has no direction, so ("Ana", "Ben") == ("Ben", "Ana").
# A frozenset ignores order AND is hashable, so it can live inside a set.
unique_pairs = set()
for person_a, person_b in friendships:
    pair = frozenset((person_a, person_b))
    if len(pair) == 2:              # ("Ana", "Ana") becomes frozenset({'Ana'}) - skip it
        unique_pairs.add(pair)      # a duplicate pair is simply ignored by the set

# Count distinct friends per person from the clean pairs.
friend_count = {}
for pair in unique_pairs:
    for person in pair:             # each person in the pair gains one friend
        friend_count[person] = friend_count.get(person, 0) + 1

# WHY this is safe: because unique_pairs has no duplicates, nobody is counted
# twice for the same friend.
# PRO VERSION: build an adjacency map of sets - the standard graph format:
#     friends = {}
#     for a, b in friendships:
#         if a != b:
#             friends.setdefault(a, set()).add(b)
#             friends.setdefault(b, set()).add(a)
#     friend_count = {person: len(f) for person, f in friends.items()}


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
    print("Day 12 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
