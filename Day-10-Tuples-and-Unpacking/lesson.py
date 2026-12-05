"""
Day 10 - Tuples & Unpacking
===========================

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
# 1. CREATING TUPLES
# =============================================================================
print("=" * 60)
print("1. Creating tuples")
print("=" * 60)

# A tuple is like a list, but written with ( ) and it can NEVER be changed.
point = (3, 4)                    # an (x, y) coordinate
rgb = (255, 128, 0)               # a colour: red, green, blue
person = ("Ana", 28, "Lisbon")    # a "record": name, age, city
empty = ()                        # an empty tuple

print(point, rgb, person, empty)
print(type(point))                # <class 'tuple'>

# GOTCHA: a ONE-item tuple needs a trailing comma.
single = (5,)                     # a tuple containing 5
not_a_tuple = (5)                 # just the number 5 - brackets only group maths
print(type(single))               # <class 'tuple'>
print(type(not_a_tuple))          # <class 'int'>

# NOTE: it's really the COMMA that makes a tuple. Brackets are often optional.
coords = 10, 20
print(coords, type(coords))       # (10, 20) <class 'tuple'>

# tuple() converts any iterable into a tuple.
print(tuple([1, 2, 3]))           # (1, 2, 3)
print(tuple("hey"))               # ('h', 'e', 'y')


# =============================================================================
# 2. READING TUPLES
# =============================================================================
print()
print("=" * 60)
print("2. Reading tuples")
print("=" * 60)

# Indexing and slicing work exactly like lists and strings.
person = ("Ana", 28, "Lisbon")
print(person[0])                  # Ana
print(person[-1])                 # Lisbon
print(person[:2])                 # ('Ana', 28) - slicing a tuple gives a tuple

# The "read-only" tools also work:
print(len(person))                # 3
print(28 in person)               # True
grades = (90, 85, 90, 70)
print(grades.count(90))           # 2 - how many times 90 appears
print(grades.index(85))           # 1 - position of the first 85
print(max(grades), min(grades), sum(grades))   # 90 70 335

# Looping works too.
for value in person:
    print("-", value)


# =============================================================================
# 3. TUPLES ARE IMMUTABLE
# =============================================================================
print()
print("=" * 60)
print("3. Tuples are immutable")
print("=" * 60)

point = (3, 4)
# These lines would CRASH, so they're commented out. Try them one at a time!
# point[0] = 10          # TypeError: 'tuple' object does not support item assignment
# point.append(5)        # AttributeError: 'tuple' object has no attribute 'append'

# You can't change a tuple, but you CAN build a new one and reuse the name.
point = (10, point[1])            # a brand-new tuple: (10, 4)
print("New point:", point)

# Joining tuples with + also creates a NEW tuple.
more = point + (99,)
print("Joined:", more)            # (10, 4, 99)

# NOTE: Why is "can't change" useful?
#   - data that should stay fixed (like a birthday) can't be changed by mistake
#   - tuples can be dictionary keys (Day 11) - lists can't
#   - a tuple tells readers "this is ONE thing with a fixed shape"


# =============================================================================
# 4. PACKING AND UNPACKING
# =============================================================================
print()
print("=" * 60)
print("4. Packing and unpacking")
print("=" * 60)

# PACKING: several values -> one tuple.
person = "Ana", 28, "Lisbon"

# UNPACKING: one tuple -> several variables, in ONE line.
name, age, city = person
print("name:", name)              # Ana
print("age: ", age)               # 28
print("city:", city)              # Lisbon

# Unpacking works with ANY iterable - lists and strings too.
first, second = [10, 20]
x, y, z = "abc"
print(first, second, x, y, z)     # 10 20 a b c

# GOTCHA: the number of variables must match the number of items.
# a, b = (1, 2, 3)    # ValueError: too many values to unpack (expected 2)
# a, b, c = (1, 2)    # ValueError: not enough values to unpack (expected 3, got 2)

# Use _ for a value you want to ignore (it's just a normal name by convention).
name, _, city = ("Ben", 34, "Oslo")
print(name, "lives in", city)


# =============================================================================
# 5. STAR EXPRESSIONS - "AND THE REST"
# =============================================================================
print()
print("=" * 60)
print("5. Star expressions")
print("=" * 60)

scores = [99, 87, 75, 60, 42]

best, *others = scores            # * collects everything left over
print("best:", best)              # 99
print("others:", others)          # [87, 75, 60, 42]

*others, worst = scores
print("worst:", worst)            # 42

first, *middle, last = scores
print("first:", first, "middle:", middle, "last:", last)

# NOTE: the starred variable is ALWAYS a list - even when unpacking a tuple,
#       and even when nothing is left over:
a, *rest = (1,)
print("rest:", rest)              # []

# GOTCHA: only ONE star is allowed per unpacking:
# *a, *b = scores                 # SyntaxError: multiple starred expressions


# =============================================================================
# 6. THE ONE-LINE SWAP
# =============================================================================
print()
print("=" * 60)
print("6. The one-line swap")
print("=" * 60)

a = "left"
b = "right"
print("before:", a, b)

# In many languages you need a temporary variable:
#   temp = a
#   a = b
#   b = temp
# In Python, packing + unpacking does it in one line:
a, b = b, a                       # right side becomes ("right", "left"), then unpacks
print("after: ", a, b)            # right left

# It works for more than two variables too - here we rotate three:
x, y, z = 1, 2, 3
x, y, z = y, z, x
print(x, y, z)                    # 2 3 1


# =============================================================================
# 7. UNPACKING IN LOOPS
# =============================================================================
print()
print("=" * 60)
print("7. Unpacking in loops")
print("=" * 60)

# A list of tuples is a very common way to store simple records.
students = [("Ana", 90), ("Ben", 82), ("Cara", 95)]

# Each tuple is unpacked into name and score as the loop runs.
for name, score in students:
    print(f"{name:<5} scored {score}")

# enumerate gives (index, item) - and item is itself a tuple, so we nest:
for position, (name, score) in enumerate(students, start=1):
    print(f"#{position}: {name} ({score})")

# zip pairs up items from two lists into tuples.
names = ["Ana", "Ben", "Cara"]
cities = ["Lisbon", "Oslo", "Lima"]
for name, city in zip(names, cities):
    print(name, "->", city)

# list(zip(...)) shows the tuples zip creates.
print(list(zip(names, cities)))

# Find the best student with a simple loop + unpacking.
best_name, best_score = students[0]
for name, score in students:
    if score > best_score:
        best_name, best_score = name, score
print("Top student:", best_name, best_score)   # Cara 95


# =============================================================================
# 8. TUPLE OR LIST?
# =============================================================================
print()
print("=" * 60)
print("8. Tuple or list?")
print("=" * 60)

# A tuple = ONE record with a fixed shape (each position MEANS something).
birthday = (1995, 7, 14)          # year, month, day
# A list = MANY items of the same kind (the count can change).
temperatures = [21.5, 22.0, 19.8]
temperatures.append(23.1)

print("birthday (tuple):", birthday)
print("temperatures (list):", temperatures)

# A list of tuples combines both ideas: many records, each with a fixed shape.
orders = [("coffee", 2, 3.50), ("cake", 1, 4.25)]
total = 0
for item, quantity, price in orders:
    total += quantity * price
print(f"Order total: {total:.2f}")   # 11.25


# =============================================================================
# 9. PRO CORNER
# =============================================================================
# (Beginners: skim this section. It uses tools you'll meet properly later.)
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

import dis
import sys
from collections import namedtuple

# PRO TIP: immutability is SHALLOW. The tuple can't change which objects it
#          holds, but a mutable object INSIDE it can still change.
t = (1, [2, 3])
t[1].append(4)
print("tuple with a list inside:", t)          # (1, [2, 3, 4])

# PRO TIP: the famous += puzzle. The list is extended, THEN assignment fails.
t = (1, [2, 3])
try:                                           # try/except: Day 22
    t[1] += [4]
except TypeError as error:
    print("TypeError:", error)
print("...but the list changed anyway:", t)    # (1, [2, 3, 4])

# PRO TIP: tuples are hashable ONLY if everything inside is hashable.
print("hash((1, 2)) works:", hash((1, 2)) == hash((1, 2)))
try:
    hash((1, [2]))
except TypeError as error:
    print("hash((1, [2])) fails:", error)

# PRO TIP: tuples are smaller than lists holding the same items
#          (no spare capacity, no growth logic).
print("list bytes: ", sys.getsizeof([1, 2, 3]))
print("tuple bytes:", sys.getsizeof((1, 2, 3)))

# PRO TIP: literal tuples are built ONCE at compile time (constant folding).
print("\nBytecode for a tuple literal:")
dis.dis("x = (1, 2, 3)")
print("Bytecode for a list literal:")
dis.dis("x = [1, 2, 3]")

# PRO TIP: namedtuple gives each position a name (more on Day 26).
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(p, p.x, p.y, p[0])                       # Point(x=3, y=4) 3 4 3
px, py = p                                     # still unpacks like a tuple
print("distance from origin:", (px ** 2 + py ** 2) ** 0.5)   # 5.0

# PRO TIP: * also SPREADS iterables inside list/tuple literals.
print([*range(3), *"ab"])                      # [0, 1, 2, 'a', 'b']


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Tuples are ordered and immutable: (1, 2, 3); one item needs (5,)")
print("- Unpacking: name, age = ('Ana', 28)")
print("- Star expressions: first, *rest = items  (rest is a list)")
print("- Swap in one line: a, b = b, a")
print("- Use tuples for fixed records, lists for growing collections")
print("\nNext up: Day 11 - Dictionaries. See you there!")
