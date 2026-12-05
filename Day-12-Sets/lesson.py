"""
Day 12 - Sets
=============

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py      (macOS/Linux: python3 lesson.py)
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

NOTE: sets have NO order, so when this file prints a set of strings the order
may differ from the comments - and even between runs. That's normal! Where
order matters for reading, we print sorted(...) instead.
"""

# =============================================================================
# 1. CREATING SETS
# =============================================================================
print("=" * 60)
print("1. Creating sets")
print("=" * 60)

# A set uses curly braces like a dict, but holds single values (no key: value).
colors = {"red", "green", "blue"}
print(sorted(colors))             # ['blue', 'green', 'red']

# Duplicates disappear automatically - every value appears at most ONCE.
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)                    # {1, 2, 3}
print(len(numbers))               # 3

# GOTCHA: {} is an empty DICTIONARY. An empty set must be written set().
empty_dict = {}
empty_set = set()
print(type(empty_dict), type(empty_set))   # <class 'dict'> <class 'set'>

# set() turns any iterable into a set.
print(sorted(set("hello")))       # ['e', 'h', 'l', 'o'] - one 'l' only
print(set([4, 4, 5]))             # {4, 5}
print(set(range(3)))              # {0, 1, 2}

# GOTCHA: sets have NO positions, so indexing doesn't work.
# colors[0]                       # TypeError: 'set' object is not subscriptable
# But you can loop over a set (in no particular order):
for color in sorted(colors):      # sorted() gives a predictable order
    print("-", color)


# =============================================================================
# 2. REMOVING DUPLICATES
# =============================================================================
print()
print("=" * 60)
print("2. Removing duplicates")
print("=" * 60)

visitors = ["ana", "ben", "ana", "cara", "ben", "ana"]
unique_visitors = set(visitors)
print("Total visits: ", len(visitors))         # 6
print("Unique people:", len(unique_visitors))  # 3
print("Who visited:  ", sorted(unique_visitors))

# NOTE: set() loses the original order. If order matters, use a dict (Day 11):
in_order = list(dict.fromkeys(visitors))
print("In first-visit order:", in_order)       # ['ana', 'ben', 'cara']

# Quick duplicate check: if the set is smaller, something was repeated.
print("Any repeats?", len(visitors) != len(set(visitors)))   # True


# =============================================================================
# 3. ADDING AND REMOVING ITEMS
# =============================================================================
print()
print("=" * 60)
print("3. Adding and removing items")
print("=" * 60)

tags = {"python"}

tags.add("code")                  # add ONE item
tags.add("python")                # already there -> nothing happens, no error
print(sorted(tags))               # ['code', 'python']

tags.update(["web", "api", "code"])   # add MANY items from any iterable
print(sorted(tags))               # ['api', 'code', 'python', 'web']

tags.remove("web")                # remove an item...
# tags.remove("web")              # ...GOTCHA: removing it AGAIN -> KeyError
tags.discard("web")               # discard() never complains if it's missing
print(sorted(tags))               # ['api', 'code', 'python']

# pop() removes and returns an ARBITRARY item (you can't choose which).
taken = tags.pop()
print("pop() took:", taken, "| left:", len(tags), "items")

tags.clear()
print("After clear:", tags)       # set()


# =============================================================================
# 4. SET OPERATIONS
# =============================================================================
print()
print("=" * 60)
print("4. Set operations")
print("=" * 60)

# Two friends' hobbies:
ana = {"chess", "hiking", "python", "music"}
ben = {"music", "python", "football"}

# UNION  |  -> everything from EITHER set
print("Union        (|):", sorted(ana | ben))
# INTERSECTION  &  -> only what's in BOTH sets
print("Intersection (&):", sorted(ana & ben))      # ['music', 'python']
# DIFFERENCE  -  -> in the first set but NOT the second
print("Ana only     (-):", sorted(ana - ben))      # ['chess', 'hiking']
print("Ben only     (-):", sorted(ben - ana))      # ['football']
# SYMMETRIC DIFFERENCE  ^  -> in exactly ONE of the sets (not both)
print("Not shared   (^):", sorted(ana ^ ben))      # ['chess', 'football', 'hiking']

# Every operator has a method version. Methods accept ANY iterable:
print(sorted(ana.union(["reading"])))
print(sorted(ana.intersection(["chess", "golf"])))  # ['chess']

# GOTCHA: operators need sets on BOTH sides.
# ana | ["reading"]               # TypeError: unsupported operand type(s)

# In-place versions change the set on the left:
team = {"Ana", "Ben"}
team |= {"Cara"}                  # same as team.update({"Cara"})
team -= {"Ben"}                   # same as team.difference_update({"Ben"})
print("Team now:", sorted(team))  # ['Ana', 'Cara']


# =============================================================================
# 5. COMPARING SETS
# =============================================================================
print()
print("=" * 60)
print("5. Comparing sets")
print("=" * 60)

required = {"python", "git"}
skills = {"python", "git", "sql", "docker"}

print(required <= skills)               # True  - subset: everything in required is in skills
print(required.issubset(skills))        # True  - same thing as a method
print(skills >= required)               # True  - superset
print(required < skills)                # True  - PROPER subset (strictly smaller)
print(skills < skills)                  # False - a set isn't a proper subset of itself
print({"java"}.isdisjoint(skills))      # True  - nothing in common
print({1, 2, 3} == {3, 2, 1})           # True  - order never matters


# =============================================================================
# 6. FAST MEMBERSHIP TESTS
# =============================================================================
print()
print("=" * 60)
print("6. Fast membership tests")
print("=" * 60)

# `in` works on lists AND sets, but sets find the answer almost instantly,
# no matter how big they are (they use hashing, like dict keys).
banned_words = {"spam", "scam", "fake"}
message = "this is not a scam or spam I promise"

blocked = []
for word in message.split():
    if word in banned_words:            # O(1) - super fast
        blocked.append(word)
print("Blocked words:", blocked)        # ['scam', 'spam']

# NOTE: a common speed-up in real programs is simply:
#   allowed = set(big_list_of_ids)   # convert ONCE
#   if user_id in allowed: ...       # then check many times, quickly


# =============================================================================
# 7. WHAT CAN GO IN A SET? + FROZENSET
# =============================================================================
print()
print("=" * 60)
print("7. Hashable items and frozenset")
print("=" * 60)

# Set items must be immutable ("hashable"): numbers, strings, tuples...
coordinates = {(0, 0), (1, 2), (0, 0)}
print(coordinates)                      # {(0, 0), (1, 2)} - duplicate tuple removed
# GOTCHA: lists can't go in a set:
# {[1, 2]}                              # TypeError: unhashable type: 'list'

# A frozenset is a set that can NEVER change - so it IS hashable.
pair = frozenset({"Ana", "Ben"})
# pair.add("Cara")                      # AttributeError: no 'add' on frozenset
meetings = {pair: "Tuesday"}            # frozensets can be dictionary keys!
same_pair = frozenset({"Ben", "Ana"})   # different order, same set
print("Meeting day:", meetings[same_pair])   # Tuesday

# All the operations still work - they just return NEW frozensets.
print(sorted(pair | {"Cara"}))          # ['Ana', 'Ben', 'Cara']


# =============================================================================
# 8. PRO CORNER
# =============================================================================
# (Beginners: skim this section - it uses timeit and sys, which come later.)
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

import sys
import timeit

# PRO TIP: membership in a list is O(n), in a set it's O(1) on average.
data_list = list(range(200_000))
data_set = set(data_list)
target = 199_999                        # worst case for the list: the very end
t_list = timeit.timeit(lambda: target in data_list, number=100)
t_set = timeit.timeit(lambda: target in data_set, number=100)
print(f"100 lookups -> list: {t_list:.4f}s   set: {t_set:.6f}s")
print(f"The set was roughly {t_list / t_set:,.0f}x faster here")

# PRO TIP: the speed costs memory - hash tables keep empty slots on purpose.
print("list bytes:", sys.getsizeof(list(range(1000))))
print("set bytes: ", sys.getsizeof(set(range(1000))))

# PRO TIP: small ints LOOK sorted in sets because hash(n) == n. Don't rely on it.
print({30, 10, 20})                     # often {10, 20, 30} - an accident!
print("hash(5) =", hash(5))

# PRO TIP: "what changed?" between two snapshots is just set difference.
yesterday = {"a.txt", "b.txt", "c.txt"}
today = {"b.txt", "c.txt", "d.txt"}
print("added:  ", sorted(today - yesterday))     # ['d.txt']
print("removed:", sorted(yesterday - today))     # ['a.txt']

# PRO TIP: methods accept several iterables at once.
print(sorted(set().union([1, 2], (2, 3), range(3, 5))))   # [1, 2, 3, 4]

# PRO TIP: a set comprehension (Day 13) builds a set in one line.
print(sorted({word.lower() for word in ["Hi", "HI", "hi", "Yo"]}))   # ['hi', 'yo']


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Sets hold UNIQUE values with NO order: {1, 2, 3}; empty set is set()")
print("- add/update to insert; remove (strict) or discard (safe) to delete")
print("- | union, & intersection, - difference, ^ symmetric difference")
print("- <= subset, >= superset, isdisjoint() for no overlap")
print("- `in` is O(1) on sets; frozenset is the hashable, immutable version")
print("\nNext up: Day 13 - Comprehensions. See you there!")
