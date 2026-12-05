"""
Day 26 - Collections & Itertools
================================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

import itertools
import math
import random
from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple


# =============================================================================
# 1. Counter - COUNTING THINGS
# =============================================================================
print("=" * 60)
print("1. Counter - counting things")
print("=" * 60)

votes = ["red", "blue", "red", "green", "red", "blue"]

# The long way (what you'd write with a plain dict):
manual = {}
for colour in votes:
    manual[colour] = manual.get(colour, 0) + 1
print("manual dict:", manual)

# The Counter way - one line, same result (and more features).
tally = Counter(votes)
print("Counter:    ", tally)                  # Counter({'red': 3, 'blue': 2, 'green': 1})
print("tally['red']:   ", tally["red"])       # 3
print("tally['purple']:", tally["purple"])    # 0 -> missing keys are 0, no KeyError
print("most_common(2): ", tally.most_common(2))

# Counter works on ANY iterable - a string is an iterable of characters.
letters = Counter("mississippi")
print("letters:", letters.most_common())       # ties keep the order first seen

# Counters can be updated and combined.
tally.update(["green", "green"])               # add more votes
print("after update:", tally)
print("total votes: ", sum(tally.values()))
# PRO TIP: Counter.total() does the same thing on Python 3.10+.


# =============================================================================
# 2. defaultdict - NO MORE KeyError
# =============================================================================
print()
print("=" * 60)
print("2. defaultdict - automatic default values")
print("=" * 60)

words = ["apple", "avocado", "banana", "blueberry", "cherry"]

# defaultdict(list): when a key is missing, it creates an EMPTY LIST for it.
by_letter = defaultdict(list)
for word in words:
    by_letter[word[0]].append(word)    # no need to check "is the key there?"
print("grouped:", dict(by_letter))     # dict() just makes it print nicely

# defaultdict(int): missing keys start at 0 - another way to count.
lengths = defaultdict(int)
for word in words:
    lengths[len(word)] += 1
print("how many words of each length:", dict(lengths))

# defaultdict(set): collect UNIQUE values per key.
visits = defaultdict(set)
for user, page in [("ana", "home"), ("ana", "shop"), ("ana", "home"), ("ben", "home")]:
    visits[user].add(page)
print("unique pages per user:", {user: sorted(pages) for user, pages in visits.items()})

# GOTCHA: just LOOKING at a missing key creates it!
counts = defaultdict(int)
print("counts['ghost'] ->", counts["ghost"], "| keys now:", list(counts))   # ['ghost'] appeared
print("Use 'in' to check safely:", "spirit" in counts)


# =============================================================================
# 3. deque - FAST AT BOTH ENDS
# =============================================================================
print()
print("=" * 60)
print("3. deque - a double-ended queue")
print("=" * 60)

queue = deque(["Ana", "Ben"])
queue.append("Cy")               # add to the RIGHT end (the back of the line)
queue.appendleft("VIP")          # add to the LEFT end (the front)
print("queue:      ", queue)
print("popleft():  ", queue.popleft())   # remove from the front -> 'VIP'
print("pop():      ", queue.pop())       # remove from the back  -> 'Cy'
print("queue now:  ", queue)

# rotate(n) moves items round in a circle - great for turn-taking games.
players = deque(["P1", "P2", "P3"])
players.rotate(-1)               # negative = rotate left: P2's turn now
print("after rotate(-1):", list(players))

# maxlen: the deque keeps only the newest items. Old ones fall off the other end.
recent_pages = deque(maxlen=3)
for page in ["home", "shop", "cart", "checkout", "thanks"]:
    recent_pages.append(page)
print("last 3 pages:", list(recent_pages))    # ['cart', 'checkout', 'thanks']


# =============================================================================
# 4. namedtuple - TUPLES WITH NAMES
# =============================================================================
print()
print("=" * 60)
print("4. namedtuple - readable records")
print("=" * 60)

# namedtuple("TypeName", [field names]) creates a NEW TYPE of tuple.
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print("p:          ", p)               # Point(x=3, y=4) - prints nicely!
print("p.x, p.y:   ", p.x, p.y)        # access by NAME
print("p[0]:       ", p[0])            # ...or by position, like any tuple
x, y = p                               # unpacking works too (Day 10)
print("unpacked:   ", x, y)
print("distance from origin:", math.hypot(p.x, p.y))   # 5.0

# Tuples are immutable: _replace() returns a NEW Point.
moved = p._replace(x=10)
print("_replace(): ", moved, "| original still:", p)
print("_asdict():  ", p._asdict())

# A realistic use: rows of data.
Employee = namedtuple("Employee", "name dept salary")   # fields can be one string
staff = [Employee("Ana", "IT", 5200), Employee("Ben", "HR", 4100), Employee("Cy", "IT", 4800)]
top = max(staff, key=lambda e: e.salary)    # readable: e.salary, not e[2]
print("highest paid:", top.name)


# =============================================================================
# 5. OrderedDict AND ChainMap
# =============================================================================
print()
print("=" * 60)
print("5. OrderedDict and ChainMap")
print("=" * 60)

# NOTE: since Python 3.7, normal dicts remember insertion order too.
#       OrderedDict is still useful for its extra methods:
od = OrderedDict(a=1, b=2, c=3)
od.move_to_end("a")                    # move 'a' to the end
print("move_to_end('a'):", list(od))   # ['b', 'c', 'a']
od.popitem(last=False)                 # remove the FIRST item
print("popitem(last=False):", list(od))

# ChainMap searches several dicts in order - first match wins.
defaults = {"theme": "light", "font_size": 12, "lang": "en"}
config_file = {"font_size": 14}
command_line = {"theme": "dark"}
settings = ChainMap(command_line, config_file, defaults)
print("theme:", settings["theme"], "| font_size:", settings["font_size"], "| lang:", settings["lang"])


# =============================================================================
# 6. itertools - BUILDING BLOCKS FOR LOOPS
# =============================================================================
print()
print("=" * 60)
print("6. itertools")
print("=" * 60)

# chain: loop over several iterables as if they were one.
print("chain:        ", list(itertools.chain([1, 2], (3,), "ab")))

# islice: slice ANY iterable (even ones without indexes, like count()).
print("islice:       ", list(itertools.islice("abcdefgh", 2, 7, 2)))   # start, stop, step

# Infinite iterators - ALWAYS limit them (islice/zip/break) or they run forever!
print("count:        ", list(itertools.islice(itertools.count(10, 5), 4)))
print("cycle:        ", list(itertools.islice(itertools.cycle("AB"), 5)))
print("repeat:       ", list(itertools.repeat("hi", 3)))

# Combinatorics.
print("product:      ", list(itertools.product("ab", [1, 2])))       # every pairing
print("permutations: ", list(itertools.permutations("abc", 2)))      # order matters
print("combinations: ", list(itertools.combinations("abc", 2)))      # order doesn't
print("all 3-digit PINs from 0/1:", ["".join(t) for t in itertools.product("01", repeat=3)])

# accumulate: running totals (or running anything).
print("accumulate:   ", list(itertools.accumulate([5, 10, -3, 8])))   # [5, 15, 12, 20]
print("running max:  ", list(itertools.accumulate([3, 1, 4, 1, 5], max)))

# groupby: groups CONSECUTIVE equal items.
for key, group in itertools.groupby("aaabccaa"):
    print(f"  groupby: {key!r} x {len(list(group))}")
# GOTCHA: notice 'a' appears twice above. Sort first for one group per key:
animals = ["cat", "cow", "dog", "duck", "crow"]
for letter, group in itertools.groupby(sorted(animals), key=lambda w: w[0]):
    print(f"  sorted groupby: {letter} -> {list(group)}")

# zip_longest: like zip, but doesn't stop at the shortest input.
print("zip_longest:  ", list(itertools.zip_longest("abc", [1, 2], fillvalue="-")))
# pairwise (Python 3.10+): overlapping pairs - great for differences.
temps = [12, 15, 11, 18]
print("pairwise diffs:", [b - a for a, b in itertools.pairwise(temps)])   # [3, -4, 7]


# =============================================================================
# 7. math - HANDY MATHS
# =============================================================================
print()
print("=" * 60)
print("7. math")
print("=" * 60)

print("sqrt(16):        ", math.sqrt(16))
print("ceil/floor(2.5): ", math.ceil(2.5), math.floor(2.5))
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3)                # False!
print("isclose(...):    ", math.isclose(0.1 + 0.2, 0.3))     # True - compare floats this way
print("gcd(12, 18):     ", math.gcd(12, 18))
print("prod([2, 3, 4]): ", math.prod([2, 3, 4]))
print("comb(5, 2):      ", math.comb(5, 2), "(ways to choose 2 of 5)")
print("factorial(5):    ", math.factorial(5))
print("dist((0,0),(3,4)):", math.dist((0, 0), (3, 4)))
print("pi, e, inf:      ", round(math.pi, 5), round(math.e, 5), math.inf)


# =============================================================================
# 8. random - (PSEUDO) RANDOM NUMBERS
# =============================================================================
print()
print("=" * 60)
print("8. random")
print("=" * 60)

# seed() makes the sequence REPEATABLE: same seed -> same "random" results.
# That's essential for tests and for reproducible experiments.
random.seed(42)
print("random():   ", round(random.random(), 4))          # float in [0.0, 1.0)
print("randint:    ", random.randint(1, 6))               # dice roll, 1-6 inclusive
print("choice:     ", random.choice(["rock", "paper", "scissors"]))
print("sample:     ", sorted(random.sample(range(1, 50), 6)))   # 6 UNIQUE numbers
print("choices:    ", random.choices(["heads", "tails"], k=5))  # with replacement
cards = ["A", "K", "Q", "J"]
random.shuffle(cards)                                     # shuffles IN PLACE, returns None
print("shuffled:   ", cards)

# PRO TIP: a private generator doesn't interfere with anyone else's seed.
rng = random.Random(2026)
print("private rng:", [rng.randint(1, 6) for _ in range(5)])

# GOTCHA: random is predictable - NEVER use it for passwords or tokens.
import secrets

token = secrets.token_hex(8)      # 16 hex characters from the OS's secure source
print("secure token length:", len(token), "(different every run)")


# =============================================================================
# 9. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

# PRO TIP: deque vs list for adding at the FRONT - O(1) vs O(n).
import timeit

n = 20_000
list_time = timeit.timeit("for i in range(n): x.insert(0, i)", setup="x = []", globals={"n": n}, number=1)
deque_time = timeit.timeit(
    "for i in range(n): x.appendleft(i)", setup="from collections import deque; x = deque()", globals={"n": n}, number=1
)
print(f"insert at front {n:,} times: list {list_time:.4f}s vs deque {deque_time:.4f}s")

# PRO TIP: Counter is a multiset - it supports maths.
a, b = Counter("aabbbc"), Counter("abccd")
print("a + b:", dict(a + b))
print("a - b:", dict(a - b), "(counts <= 0 disappear)")
print("a & b:", dict(a & b), "(minimum)")
print("anagram check:", Counter("listen") == Counter("silent"))

# PRO TIP: sliding-window average in O(n) with a deque.
def moving_average(values, window):
    buffer, total, out = deque(), 0, []
    for value in values:
        buffer.append(value)
        total += value
        if len(buffer) > window:
            total -= buffer.popleft()   # drop the oldest value from the running total
        if len(buffer) == window:
            out.append(total / window)
    return out


print("moving average:", moving_average([1, 2, 3, 4, 5, 6], 3))

# PRO TIP: math.fsum avoids floating-point drift.
print("sum([0.1]*10):  ", sum([0.1] * 10))
print("fsum([0.1]*10): ", math.fsum([0.1] * 10))

# PRO TIP: batched() is built into itertools on 3.12+. The classic recipe works everywhere:
def batched(iterable, size):
    iterator = iter(iterable)
    while chunk := tuple(itertools.islice(iterator, size)):   # walrus operator (3.8+)
        yield chunk   # (yield makes this a generator - that's tomorrow's topic!)


print("batched recipe:", list(batched(range(7), 3)))

# PRO TIP: namedtuples are as small as plain tuples (no per-object __dict__).
import sys

print("size of Point(3, 4):", sys.getsizeof(Point(3, 4)), "bytes | size of {'x':3,'y':4}:",
      sys.getsizeof({"x": 3, "y": 4}), "bytes")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Counter counts, defaultdict groups, deque queues, namedtuple names")
print("- OrderedDict adds move_to_end; ChainMap layers dicts")
print("- itertools: chain, islice, count, product, combinations, groupby, accumulate")
print("- groupby needs sorted input; infinite iterators need a limit")
print("- math.isclose for floats; seed random for repeatable results")
print("- Use secrets, not random, for anything security-related")
print("\nNext up: Day 27 - Iterators & Generators.")
