"""
Day 11 - Dictionaries
=====================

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
"""

# =============================================================================
# 1. CREATING DICTIONARIES
# =============================================================================
print("=" * 60)
print("1. Creating dictionaries")
print("=" * 60)

# A dictionary stores KEY: VALUE pairs inside curly braces { }.
# You look things up by KEY instead of by position.
ages = {"Ana": 28, "Ben": 34, "Cara": 25}
print(ages)                         # {'Ana': 28, 'Ben': 34, 'Cara': 25}
print(len(ages))                    # 3 - the number of key/value PAIRS

# Values can be anything: numbers, strings, lists, even other dicts.
book = {
    "title": "Dune",
    "year": 1965,
    "tags": ["sci-fi", "classic"],
    "available": True,
}
print(book)

# Other ways to build a dictionary:
empty = {}                                    # GOTCHA: {} is an empty DICT, not a set
person = dict(name="Ana", city="Lisbon")      # keyword style (keys become strings)
pairs = dict([("x", 1), ("y", 2)])            # from (key, value) tuples - Day 10!
print(empty, person, pairs)

# Keys are UNIQUE. If you repeat a key, the last value wins.
dupes = {"a": 1, "a": 2}
print(dupes)                        # {'a': 2}


# =============================================================================
# 2. READING VALUES: [] vs .get()
# =============================================================================
print()
print("=" * 60)
print("2. Reading values")
print("=" * 60)

ages = {"Ana": 28, "Ben": 34, "Cara": 25}

# Square brackets: give the key, get the value.
print(ages["Ben"])                  # 34

# GOTCHA: a missing key CRASHES with KeyError.
# print(ages["Zoe"])                # KeyError: 'Zoe'

# .get() returns None (or a default you choose) instead of crashing.
print(ages.get("Zoe"))              # None
print(ages.get("Zoe", 0))           # 0
print(ages.get("Ana", 0))           # 28 - the real value when the key exists

# `in` checks whether a KEY exists.
print("Ana" in ages)                # True
print("Zoe" in ages)                # False
print(28 in ages)                   # False! `in` looks at KEYS, not values
print(28 in ages.values())          # True - search the values explicitly

# A safe lookup with if/else:
name = "Zoe"
if name in ages:
    print(name, "is", ages[name])
else:
    print(name, "is not in the dictionary")


# =============================================================================
# 3. ADDING, CHANGING AND REMOVING
# =============================================================================
print()
print("=" * 60)
print("3. Adding, changing and removing")
print("=" * 60)

stock = {"apples": 10, "pears": 4}

stock["bananas"] = 6                # NEW key -> adds a pair
stock["apples"] = 12                # EXISTING key -> replaces the value
stock["pears"] += 1                 # update using the old value (4 + 1)
print(stock)                        # {'apples': 12, 'pears': 5, 'bananas': 6}

# update() adds or overwrites several pairs at once.
stock.update({"kiwis": 8, "apples": 0})
print(stock)

# pop() removes a key AND returns its value.
sold_out = stock.pop("apples")
print("Removed apples, value was:", sold_out)   # 0
# pop() with a default doesn't crash if the key is missing:
print(stock.pop("mangoes", "not found"))        # not found

# del removes a key (KeyError if it's missing).
del stock["kiwis"]
print(stock)                        # {'pears': 5, 'bananas': 6}

# popitem() removes the LAST inserted pair (handy for "undo").
last_key, last_value = stock.popitem()
print("popitem gave:", last_key, last_value)    # bananas 6

stock.clear()                       # remove everything
print("After clear:", stock)        # {}


# =============================================================================
# 4. LOOPING OVER A DICTIONARY
# =============================================================================
print()
print("=" * 60)
print("4. Looping")
print("=" * 60)

prices = {"apple": 0.5, "bread": 2.25, "milk": 1.1}

# Looping over a dict directly gives you its KEYS (in insertion order).
for item in prices:
    print("key:", item)

# .values() gives just the values.
total = 0
for price in prices.values():
    total += price
print(f"Total of all prices: {total:.2f}")

# .items() gives (key, value) tuples - unpack them like on Day 10.
for item, price in prices.items():
    print(f"{item:<6} costs {price:.2f}")

# keys(), values() and items() can be turned into lists.
print(list(prices.keys()))          # ['apple', 'bread', 'milk']
print(list(prices.values()))        # [0.5, 2.25, 1.1]
print(list(prices.items()))         # [('apple', 0.5), ('bread', 2.25), ('milk', 1.1)]

# Sorting a dict's keys (dicts themselves keep insertion order):
for item in sorted(prices):
    print("alphabetical:", item)

# GOTCHA: don't add/remove keys while looping over the same dict.
#   for k in prices: del prices[k]   -> RuntimeError: dictionary changed size...
# Loop over a COPY of the keys instead:
for item in list(prices):
    if prices[item] < 1:
        del prices[item]
print("Without cheap items:", prices)


# =============================================================================
# 5. COUNTING AND GROUPING PATTERNS
# =============================================================================
print()
print("=" * 60)
print("5. Counting and grouping")
print("=" * 60)

# COUNTING: how many times does each word appear?
words = ["red", "blue", "red", "green", "red", "blue"]
counts = {}
for word in words:
    # get(word, 0) is 0 the first time we see a word, then the running total.
    counts[word] = counts.get(word, 0) + 1
print("Counts:", counts)            # {'red': 3, 'blue': 2, 'green': 1}

# Find the most common word with a simple loop.
top_word = None
top_count = 0
for word, count in counts.items():
    if count > top_count:
        top_word, top_count = word, count
print("Most common:", top_word, top_count)      # red 3

# GROUPING: put names into lists by first letter.
names = ["Ana", "Ben", "Alex", "Bea", "Cara"]
by_letter = {}
for name in names:
    first = name[0]
    if first not in by_letter:      # first time we see this letter...
        by_letter[first] = []       # ...start an empty list for it
    by_letter[first].append(name)
print("Grouped:", by_letter)

# setdefault(key, default) returns the value - inserting the default first if
# the key is missing. It shortens the grouping pattern to one line:
by_length = {}
for name in names:
    by_length.setdefault(len(name), []).append(name)
print("By length:", by_length)      # {3: ['Ana', 'Ben', 'Bea'], 4: ['Alex', 'Cara']}


# =============================================================================
# 6. NESTED DICTIONARIES
# =============================================================================
print()
print("=" * 60)
print("6. Nested dictionaries")
print("=" * 60)

users = {
    "ana": {"age": 28, "langs": ["Python", "SQL"]},
    "ben": {"age": 34, "langs": ["Go"]},
}

# Chain the lookups from left to right.
print(users["ana"]["age"])          # 28
print(users["ana"]["langs"][0])     # Python

# Change nested data in place.
users["ben"]["langs"].append("Rust")
users["cara"] = {"age": 25, "langs": []}       # add a whole new user

for username, info in users.items():
    langs = ", ".join(info["langs"]) or "(none yet)"
    print(f"{username}: {info['age']} years, knows {langs}")

# GOTCHA: inside an f-string with double quotes, use single quotes for keys:
#         f"{info['age']}"  - not  f"{info["age"]}"  (that only works in 3.12+)


# =============================================================================
# 7. MERGING DICTIONARIES
# =============================================================================
print()
print("=" * 60)
print("7. Merging dictionaries")
print("=" * 60)

defaults = {"theme": "light", "size": 12, "lang": "en"}
user_prefs = {"size": 16, "theme": "dark"}

# The | operator (Python 3.9+) makes a NEW merged dict. Right side wins clashes.
settings = defaults | user_prefs
print(settings)                     # {'theme': 'dark', 'size': 16, 'lang': 'en'}

# ** unpacking does the same and works on older Pythons.
settings_old_style = {**defaults, **user_prefs}
print(settings == settings_old_style)          # True

# |= updates a dict in place (like .update()).
defaults |= {"lang": "pt"}
print(defaults)


# =============================================================================
# 8. PRO CORNER
# =============================================================================
# (Beginners: skim this section - it peeks under the hood.)
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

import sys
import timeit

# PRO TIP: dicts are HASH TABLES. hash() turns a key into an integer that
#          picks a slot, so lookups are O(1) on average.
print("hash(42):", hash(42))        # small ints hash to themselves
print("hash of a tuple works:", isinstance(hash((1, 2)), int))
try:
    {["a", "list"]: 1}
except TypeError as error:          # try/except: Day 22
    print("List as key ->", error)  # unhashable type: 'list'

# PRO TIP: equal objects must have equal hashes, so 1, 1.0 and True are
#          the SAME key. The first key object is kept, the last value wins.
d = {1: "int"}
d[1.0] = "float"
d[True] = "bool"
print("1 / 1.0 / True ->", d)      # {1: 'bool'}

# PRO TIP: dict lookup stays fast no matter how big the dict is,
#          while searching a list gets slower as it grows.
big_list = list(range(100_000))
big_dict = dict.fromkeys(big_list)
t_list = timeit.timeit(lambda: 99_999 in big_list, number=200)
t_dict = timeit.timeit(lambda: 99_999 in big_dict, number=200)
print(f"200 lookups in a list: {t_list:.4f}s   in a dict: {t_dict:.6f}s")

# PRO TIP: keys()/items() views are LIVE and support set operations.
a = {"x": 1, "y": 2}
b = {"y": 3, "z": 4}
keys_view = a.keys()
a["new"] = 0
print("live view:", list(keys_view))           # includes 'new'
print("shared keys:", a.keys() & b.keys())     # {'y'}

# PRO TIP: dict.fromkeys with a mutable default shares ONE object.
shared = dict.fromkeys(["a", "b"], [])
shared["a"].append(1)
print("fromkeys trap:", shared)     # {'a': [1], 'b': [1]}

# PRO TIP: a dict's memory grows in steps, like a list.
print("empty dict bytes:", sys.getsizeof({}))
print("dict with 10 keys:", sys.getsizeof(dict.fromkeys(range(10))))


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Dicts map unique KEYS to VALUES: {'key': value}")
print("- d[key] crashes on a missing key; d.get(key, default) doesn't")
print("- Loop with .keys(), .values() and .items()")
print("- Counting: d[k] = d.get(k, 0) + 1   Grouping: d.setdefault(k, []).append(x)")
print("- Keys must be hashable (str, int, tuple...); lookups are O(1)")
print("\nNext up: Day 12 - Sets. See you there!")
