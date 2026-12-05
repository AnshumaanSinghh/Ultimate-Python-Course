"""
Day 13 - Comprehensions
=======================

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
# 1. FROM LOOP TO COMPREHENSION
# =============================================================================
print("=" * 60)
print("1. From loop to comprehension")
print("=" * 60)

# The accumulator pattern you know from Day 9:
squares_loop = []
for n in range(1, 6):
    squares_loop.append(n * n)
print("loop:         ", squares_loop)      # [1, 4, 9, 16, 25]

# The SAME thing as a list comprehension:
squares = [n * n for n in range(1, 6)]
print("comprehension:", squares)           # [1, 4, 9, 16, 25]

# How to read it:  [ WHAT-TO-KEEP   for NAME in WHERE-FROM ]
#                  [ n * n          for n    in range(1, 6) ]
# NOTE: the expression at the front can be ANYTHING that produces a value.

names = ["ana", "ben", "cara"]
print([name.upper() for name in names])      # ['ANA', 'BEN', 'CARA']
print([len(name) for name in names])         # [3, 3, 4]
print([name[0] for name in names])           # ['a', 'b', 'c']
print([float(p) for p in "1.5 2.25 3".split()])   # [1.5, 2.25, 3.0]

# Comprehensions work over ANY iterable - strings, tuples, ranges, dicts...
print([char * 2 for char in "abc"])          # ['aa', 'bb', 'cc']


# =============================================================================
# 2. FILTERING WITH if
# =============================================================================
print()
print("=" * 60)
print("2. Filtering with if")
print("=" * 60)

numbers = [5, 12, 7, 20, 3, 18]

# An `if` at the END keeps only the items where the condition is True.
big = [n for n in numbers if n > 10]
print("Bigger than 10:", big)               # [12, 20, 18]

# You can transform AND filter at the same time.
evens_squared = [n * n for n in numbers if n % 2 == 0]
print("Even numbers squared:", evens_squared)   # [144, 400, 324]

# The loop version, for comparison:
evens_squared_loop = []
for n in numbers:
    if n % 2 == 0:
        evens_squared_loop.append(n * n)
print("Same with a loop:", evens_squared_loop)

# Filtering strings:
words = ["apple", "Banana", "cherry", "Date", "elderberry"]
capitalised = [w for w in words if w[0].isupper()]
print("Capitalised words:", capitalised)    # ['Banana', 'Date']
long_words = [w for w in words if len(w) > 5]
print("Long words:", long_words)            # ['Banana', 'cherry', 'elderberry']


# =============================================================================
# 3. CHOOSING A VALUE WITH if ... else
# =============================================================================
print()
print("=" * 60)
print("3. Choosing a value with if ... else")
print("=" * 60)

# A conditional expression (Day 6) at the FRONT picks a value for EVERY item.
labels = ["even" if n % 2 == 0 else "odd" for n in range(1, 6)]
print(labels)                               # ['odd', 'even', 'odd', 'even', 'odd']

# Replace negative numbers with 0 (nothing is removed - 5 in, 5 out):
readings = [3, -1, 4, -5, 9]
clean = [r if r >= 0 else 0 for r in readings]
print("Clamped:", clean)                    # [3, 0, 4, 0, 9]

# GOTCHA: this is a SyntaxError - "else" can't be used in the filter position:
#   [r for r in readings if r >= 0 else 0]
# Rule of thumb:
#   only `if`        -> goes at the END   (filter)
#   `if ... else`    -> goes at the FRONT (choose)

# Both together: choose a label, but only for non-zero numbers.
signs = ["+" if n > 0 else "-" for n in [3, 0, -2, 7] if n != 0]
print("Signs (zeros skipped):", signs)      # ['+', '-', '+']


# =============================================================================
# 4. DICT COMPREHENSIONS
# =============================================================================
print()
print("=" * 60)
print("4. Dict comprehensions")
print("=" * 60)

# Curly braces + key: value  ->  a dictionary.
names = ["ana", "ben", "cara"]
name_lengths = {name: len(name) for name in names}
print(name_lengths)                         # {'ana': 3, 'ben': 3, 'cara': 4}

# Squares lookup table:
square_of = {n: n * n for n in range(1, 6)}
print(square_of)                            # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
print("Square of 4:", square_of[4])

# Filter a dict with .items() (Day 11) + unpacking (Day 10):
prices = {"apple": 0.5, "melon": 3.0, "kiwi": 0.25, "mango": 1.75}
cheap = {item: price for item, price in prices.items() if price < 1}
print("Cheap fruit:", cheap)                # {'apple': 0.5, 'kiwi': 0.25}

# Transform every value (e.g. apply a 10% discount):
sale = {item: round(price * 0.9, 2) for item, price in prices.items()}
print("On sale:", sale)

# Swap keys and values (only safe if the values are unique!):
codes = {"PT": "Portugal", "NO": "Norway"}
country_to_code = {country: code for code, country in codes.items()}
print(country_to_code)                      # {'Portugal': 'PT', 'Norway': 'NO'}

# Build a dict from two lists with zip (Day 8):
keys = ["name", "age"]
values = ["Ana", 28]
print({k: v for k, v in zip(keys, values)})   # {'name': 'Ana', 'age': 28}


# =============================================================================
# 5. SET COMPREHENSIONS
# =============================================================================
print()
print("=" * 60)
print("5. Set comprehensions")
print("=" * 60)

# Curly braces + a single expression  ->  a set (duplicates vanish).
words = ["Hello", "hello", "HELLO", "world", "World"]
unique_lower = {w.lower() for w in words}
print(sorted(unique_lower))                 # ['hello', 'world']

emails = ["ana@gmail.com", "ben@work.org", "cara@gmail.com"]
domains = {email.split("@")[1] for email in emails}
print(sorted(domains))                      # ['gmail.com', 'work.org']

# GOTCHA: {} with ONE expression is a set; with key: value it's a dict.
print(type({x for x in "ab"}), type({x: 1 for x in "ab"}))


# =============================================================================
# 6. NESTED COMPREHENSIONS
# =============================================================================
print()
print("=" * 60)
print("6. Nested comprehensions")
print("=" * 60)

# Several `for` clauses run in the SAME ORDER as nested loops would.
pairs = [(x, y) for x in [1, 2] for y in ["a", "b"]]
print(pairs)                                # [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
# Equivalent loop:
#   for x in [1, 2]:
#       for y in ["a", "b"]:
#           pairs.append((x, y))

# FLATTENING a list of lists - the outer loop comes FIRST.
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [n for row in matrix for n in row]
print("Flattened:", flat)                   # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# A comprehension INSIDE a comprehension builds a list of lists.
grid = [[0 for col in range(3)] for row in range(2)]
grid[0][0] = 1                              # only the first row changes - rows are independent
print("Grid:", grid)                        # [[1, 0, 0], [0, 0, 0]]

times_table = [[row * col for col in range(1, 5)] for row in range(1, 5)]
for row in times_table:
    print("  ", row)

# Transposing (rows become columns):
transposed = [[row[i] for row in matrix] for i in range(3)]
print("Transposed:", transposed)            # [[1, 4, 7], [2, 5, 8], [3, 6, 9]]


# =============================================================================
# 7. READABILITY FIRST
# =============================================================================
print()
print("=" * 60)
print("7. Readability first")
print("=" * 60)

# A comprehension is great when it reads like a sentence:
temps_c = [12, 18, 25, 31]
temps_f = [c * 9 / 5 + 32 for c in temps_c]
print("Fahrenheit:", temps_f)               # [53.6, 64.4, 77.0, 87.8]

# But when the logic grows, a normal loop is clearer. Compare:
data = [[3, None, -2], [0, 5]]
# Hard to read:
too_clever = [x * 2 if x > 0 else 0 if x == 0 else -x for row in data for x in row if x is not None]
# Easy to read:
clear = []
for row in data:
    for x in row:
        if x is None:
            continue                        # skip missing values
        if x > 0:
            clear.append(x * 2)
        elif x == 0:
            clear.append(0)
        else:
            clear.append(-x)
print(too_clever == clear, clear)           # True [6, 2, 0, 10]

# GOTCHA: don't use a comprehension just for side effects like printing.
#   [print(x) for x in items]   <- builds a pointless list of None values
# Use a plain loop instead:
for t in temps_c:
    print(f"  {t} C")


# =============================================================================
# 8. PRO CORNER
# =============================================================================
# (Beginners: skim this. It uses timeit, dis and generators from later days.)
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

import dis
import sys
import timeit

# PRO TIP: comprehensions have their OWN scope - the loop name doesn't leak.
x = "outer value"
squares = [x * x for x in range(3)]
print("x after the comprehension:", x)      # outer value
for y in range(3):
    pass
print("y after a for loop:", y)             # 2 - regular loops DO leak

# PRO TIP: comprehensions are usually faster than for + append.
setup = "data = list(range(1000))"
loop_code = """
result = []
for n in data:
    result.append(n * 2)
"""
comp_code = "result = [n * 2 for n in data]"
t_loop = timeit.timeit(loop_code, setup=setup, number=2000)
t_comp = timeit.timeit(comp_code, setup=setup, number=2000)
print(f"loop + append: {t_loop:.3f}s   comprehension: {t_comp:.3f}s")

# PRO TIP: look for LIST_APPEND in the bytecode - no method lookup per item.
print("\nBytecode of a list comprehension (look for LIST_APPEND):")
dis.dis("[n * 2 for n in data]")

# PRO TIP: a GENERATOR EXPRESSION (round brackets) is lazy - no big list.
big_list = [n * n for n in range(100_000)]
lazy = (n * n for n in range(100_000))
print("\nlist bytes:     ", sys.getsizeof(big_list))
print("generator bytes:", sys.getsizeof(lazy))       # tiny - it stores no items
print("sum from generator:", sum(n * n for n in range(100_000)))
# Inside a function call, the extra brackets can be dropped: sum(n for n in ...)

# PRO TIP: the walrus operator := (3.8+) avoids computing a value twice.
raw = ["10", "abc", "7", "", "42"]
parsed = [number for text in raw if (number := len(text)) > 1]
print("Lengths > 1 via walrus:", parsed)    # [2, 3, 2]

# PRO TIP: late binding - every lambda sees the FINAL value of i (Day 16).
funcs = [lambda: i for i in range(3)]
print("Late binding:", [f() for f in funcs])        # [2, 2, 2]
funcs_fixed = [lambda i=i: i for i in range(3)]
print("Fixed with i=i:", [f() for f in funcs_fixed])  # [0, 1, 2]


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- List: [expr for x in items]    Dict: {k: v for ...}    Set: {expr for ...}")
print("- Filter with `if` at the END; choose with `a if cond else b` at the FRONT")
print("- Multiple `for` clauses run in nested-loop order (great for flattening)")
print("- [[0 for c in range(3)] for r in range(3)] builds independent rows")
print("- If it doesn't read like a sentence, use a normal loop")
print("\nNext up: Day 14 - Functions Basics. See you there!")
