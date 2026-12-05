"""
Day 09 - Lists
==============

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
# 1. CREATING LISTS
# =============================================================================
print("=" * 60)
print("1. Creating lists")
print("=" * 60)

# A list is written with square brackets [ ] and items separated by commas.
fruits = ["apple", "banana", "cherry"]
numbers = [10, 20, 30, 40]
mixed = ["Ana", 25, True, 3.5]   # a list CAN mix types...
# NOTE: ...but in real code a list usually holds items of the SAME kind
#       (all names, all prices). That makes it easier to loop over.
empty = []                       # an empty list - we'll fill it later

print(fruits)                    # ['apple', 'banana', 'cherry']
print(numbers)
print(mixed)
print("Empty list:", empty)

# len() tells you how many items a list has - just like it did for strings.
print("Number of fruits:", len(fruits))   # 3

# list() turns any "iterable" (something you can loop over) into a list.
print(list("abc"))               # ['a', 'b', 'c'] - each character becomes an item
print(list(range(5)))            # [0, 1, 2, 3, 4]


# =============================================================================
# 2. INDEXING AND SLICING
# =============================================================================
print()
print("=" * 60)
print("2. Indexing and slicing")
print("=" * 60)

colors = ["red", "orange", "yellow", "green", "blue"]
#  index:   0        1         2         3       4
#  negative:-5      -4        -3        -2      -1

print(colors[0])      # red    - the FIRST item is at index 0
print(colors[2])      # yellow
print(colors[-1])     # blue   - negative indexes count from the end
print(colors[-2])     # green

# Slicing: list[start:stop:step] - exactly like strings (Day 4).
# The stop index is NOT included.
print(colors[1:3])    # ['orange', 'yellow']
print(colors[:2])     # ['red', 'orange']           (from the start)
print(colors[3:])     # ['green', 'blue']           (to the end)
print(colors[::2])    # ['red', 'yellow', 'blue']   (every 2nd item)
print(colors[::-1])   # reversed copy of the list

# GOTCHA: an index past the end CRASHES, but a slice past the end doesn't.
# print(colors[10])   # IndexError: list index out of range
print(colors[3:100])  # ['green', 'blue'] - slices just stop at the end


# =============================================================================
# 3. LISTS ARE MUTABLE (CHANGEABLE)
# =============================================================================
print()
print("=" * 60)
print("3. Lists are mutable")
print("=" * 60)

# Strings can't be changed in place ("immutable"), but lists CAN ("mutable").
pets = ["cat", "dog", "fish"]
pets[1] = "parrot"              # replace the item at index 1
print(pets)                     # ['cat', 'parrot', 'fish']

# You can even replace a whole slice - and the new slice can be a different size.
pets[0:2] = ["hamster", "rabbit", "turtle"]
print(pets)                     # ['hamster', 'rabbit', 'turtle', 'fish']

# Compare with strings:
word = "cat"
# word[0] = "b"                 # TypeError: 'str' object does not support item assignment
word = "b" + word[1:]           # with strings you must build a NEW string instead
print(word)                     # bat


# =============================================================================
# 4. ADDING ITEMS
# =============================================================================
print()
print("=" * 60)
print("4. Adding items: append, insert, extend")
print("=" * 60)

tasks = ["email"]
tasks.append("code")            # append adds ONE item to the END
print(tasks)                    # ['email', 'code']

tasks.insert(0, "coffee")       # insert(position, item) - put it BEFORE that position
print(tasks)                    # ['coffee', 'email', 'code']

tasks.extend(["lunch", "gym"])  # extend adds EVERY item from another list
print(tasks)                    # ['coffee', 'email', 'code', 'lunch', 'gym']

# GOTCHA: append with a list adds the whole list as ONE item (a list inside a list).
demo = [1, 2]
demo.append([3, 4])
print("append([3, 4]):", demo)  # [1, 2, [3, 4]]
demo = [1, 2]
demo.extend([3, 4])
print("extend([3, 4]):", demo)  # [1, 2, 3, 4]

# The + operator joins two lists into a NEW list (the originals don't change).
combined = [1, 2] + [3, 4]
print(combined)                 # [1, 2, 3, 4]
# The * operator repeats a list.
print(["hi"] * 3)               # ['hi', 'hi', 'hi']


# =============================================================================
# 5. REMOVING ITEMS
# =============================================================================
print()
print("=" * 60)
print("5. Removing items: remove, pop, del, clear")
print("=" * 60)

tasks = ["coffee", "email", "code", "lunch", "gym"]

tasks.remove("gym")             # remove the first item EQUAL to "gym"
print(tasks)                    # ['coffee', 'email', 'code', 'lunch']

last = tasks.pop()              # pop() removes AND RETURNS the last item
print("Popped:", last)          # lunch
print(tasks)                    # ['coffee', 'email', 'code']

first = tasks.pop(0)            # pop(index) removes the item at that index
print("Popped:", first)         # coffee

del tasks[0]                    # del deletes by position (it returns nothing)
print(tasks)                    # ['code']

tasks.clear()                   # remove EVERYTHING
print(tasks)                    # []

# GOTCHA: remove() crashes if the item isn't in the list. Check first:
shopping = ["milk", "eggs"]
if "bread" in shopping:
    shopping.remove("bread")
else:
    print("bread wasn't on the list - nothing removed")


# =============================================================================
# 6. SEARCHING, COUNTING AND MATHS
# =============================================================================
print()
print("=" * 60)
print("6. Searching, counting and maths")
print("=" * 60)

scores = [70, 85, 90, 85, 60]

print(85 in scores)             # True  - "in" checks if a value is in the list
print(100 not in scores)        # True
print(scores.index(85))         # 1     - position of the FIRST 85
print(scores.count(85))         # 2     - how many times 85 appears

# Built-in functions that work on lists of numbers:
print("Count:", len(scores))    # 5
print("Lowest:", min(scores))   # 60
print("Highest:", max(scores))  # 90
print("Total:", sum(scores))    # 390
average = sum(scores) / len(scores)
print(f"Average: {average:.1f}")   # 78.0 - f-string formatting from Day 5


# =============================================================================
# 7. SORTING
# =============================================================================
print()
print("=" * 60)
print("7. Sorting: sort() vs sorted()")
print("=" * 60)

nums = [5, 2, 9, 1]
nums.sort()                     # sorts the list ITSELF ("in place")
print(nums)                     # [1, 2, 5, 9]

nums.sort(reverse=True)         # largest first
print(nums)                     # [9, 5, 2, 1]

original = [3, 1, 2]
new_list = sorted(original)     # sorted() makes a NEW sorted list
print("original:", original)    # [3, 1, 2] - untouched
print("sorted:  ", new_list)    # [1, 2, 3]

# GOTCHA: sort() returns None, so never write nums = nums.sort()
broken = [3, 1, 2]
result = broken.sort()
print("broken.sort() returned:", result)   # None

# Strings sort alphabetically - but UPPERCASE letters come before lowercase!
words = ["banana", "Apple", "cherry"]
print(sorted(words))                 # ['Apple', 'banana', 'cherry']
print(sorted(["b", "A", "a", "B"]))  # ['A', 'B', 'a', 'b'] - ALL capitals first
# key= tells sorted HOW to compare. str.lower compares lowercase versions.
print(sorted(["b", "A", "a", "B"], key=str.lower))   # ['A', 'a', 'b', 'B']
# key=len sorts by length.
print(sorted(["kiwi", "fig", "banana"], key=len))    # ['fig', 'kiwi', 'banana']

# reverse() flips the order in place (no sorting involved).
letters = ["a", "b", "c"]
letters.reverse()
print(letters)                       # ['c', 'b', 'a']


# =============================================================================
# 8. LOOPING OVER LISTS
# =============================================================================
print()
print("=" * 60)
print("8. Looping over lists")
print("=" * 60)

fruits = ["apple", "banana", "cherry"]

# The simplest loop: one item at a time.
for fruit in fruits:
    print("I like", fruit)

# enumerate() gives you the position AND the item (Day 8).
for position, fruit in enumerate(fruits, start=1):
    print(f"{position}. {fruit}")

# The "accumulator" pattern: start with an empty list and append as you go.
squares = []
for n in range(1, 6):
    squares.append(n * n)
print("Squares:", squares)           # [1, 4, 9, 16, 25]

# Filtering: keep only the items you want.
prices = [4.99, 12.50, 0.99, 25.00, 7.25]
cheap = []
for price in prices:
    if price < 10:
        cheap.append(price)
print("Under 10:", cheap)            # [4.99, 0.99, 7.25]

# GOTCHA: don't remove items from a list WHILE looping over it - items get skipped.
nums = [2, 4, 5, 6]
for n in nums[:]:                    # nums[:] is a COPY, so it's safe to change nums
    if n % 2 == 0:
        nums.remove(n)
print("Odd numbers left:", nums)     # [5]


# =============================================================================
# 9. NAMES, REFERENCES AND COPIES
# =============================================================================
print()
print("=" * 60)
print("9. Names, references and copies")
print("=" * 60)

# A variable is a NAME (a label) attached to an object - not a box holding it.
a = [1, 2, 3]
b = a                       # b is a second label on the SAME list
b.append(4)
print("a:", a)              # [1, 2, 3, 4] - a changed too!
print("a is b:", a is b)    # True - "is" checks if two names point to the same object

# Three ways to make a real (shallow) copy:
c = a.copy()
d = list(a)
e = a[:]
c.append(99)
print("a after changing c:", a)   # [1, 2, 3, 4] - unchanged
print("c:", c)                    # [1, 2, 3, 4, 99]
print("a is c:", a is c)          # False - different objects
print("a == c:", a == c)          # False now (c has an extra item)
print("a == d == e:", a == d == e)  # True - same contents

# Lists of lists (nested lists) are great for grids and tables.
grid = [
    [1, 2, 3],
    [4, 5, 6],
]
print(grid[1][2])           # 6 - row 1, column 2


# =============================================================================
# 10. PRO CORNER
# =============================================================================
# (Beginners: skim this section. It uses modules you'll meet properly later.)
print()
print("=" * 60)
print("10. Pro corner")
print("=" * 60)

import copy
import sys

# PRO TIP: A shallow copy shares the inner lists. deepcopy copies them too.
matrix = [[1, 2], [3, 4]]
shallow = matrix.copy()
deep = copy.deepcopy(matrix)
matrix[0][0] = 100
print("original:", matrix)        # [[100, 2], [3, 4]]
print("shallow: ", shallow)       # [[100, 2], [3, 4]]  <- inner list is shared!
print("deep:    ", deep)          # [[1, 2], [3, 4]]    <- fully independent

# PRO TIP: the [[0] * 3] * 3 trap - * copies REFERENCES, not lists.
bad_grid = [[0] * 3] * 3
bad_grid[0][0] = 1
print("bad grid: ", bad_grid)     # every row changed!
good_grid = []
for _ in range(3):                # build a NEW row each time
    good_grid.append([0] * 3)
good_grid[0][0] = 1
print("good grid:", good_grid)

# PRO TIP: CPython over-allocates when a list grows, so append() is usually
#          instant ("amortised O(1)"). The size jumps in steps, not every append.
growing = []
sizes_seen = []
for i in range(20):
    size = sys.getsizeof(growing)
    if size not in sizes_seen:
        sizes_seen.append(size)
        print(f"  len={len(growing):2}  bytes={size}")
    growing.append(i)
# NOTE: exact byte counts differ by Python version and platform.

# PRO TIP: sorting is STABLE - equal items keep their original order. So you can
#          sort by a secondary key first, then by the primary key.
people = ["Zoe:30", "Adam:25", "Mia:30", "Ben:25"]
people.sort()                                      # 1) alphabetical
people.sort(key=lambda p: int(p.split(":")[1]))    # 2) by age (lambda: Day 17)
print(people)   # ['Adam:25', 'Ben:25', 'Mia:30', 'Zoe:30'] - names stay sorted per age


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Lists are ordered, mutable collections written with [ ]")
print("- Index with list[i], slice with list[start:stop:step]")
print("- append/insert/extend add items; remove/pop/del/clear remove them")
print("- sort() changes the list and returns None; sorted() returns a new list")
print("- b = a is NOT a copy; use a.copy(), list(a) or a[:]")
print("\nNext up: Day 10 - Tuples & Unpacking. See you there!")
