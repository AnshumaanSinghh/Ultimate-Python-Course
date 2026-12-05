"""
Day 17 - Lambda & Functional Tools
==================================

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

from functools import partial, reduce   # tools from the standard library

# =============================================================================
# 1. LAMBDA - A FUNCTION IN ONE EXPRESSION
# =============================================================================
print("=" * 60)
print("1. lambda")
print("=" * 60)


# A normal function...
def add(a, b):
    return a + b


# ...and the same thing as a lambda: lambda <parameters>: <expression>
# The expression's value is returned automatically - there is no 'return'.
add_lambda = lambda a, b: a + b  # noqa: E731 (assigned only to compare with def)

print("def    :", add(2, 3))          # 5
print("lambda :", add_lambda(2, 3))   # 5

# A lambda can use a conditional EXPRESSION (value_if_true if test else value_if_false)
describe = lambda n: "even" if n % 2 == 0 else "odd"  # noqa: E731
print("7 is", describe(7))            # odd

# Lambdas with no parameters, or with default values, are allowed too.
say_hi = lambda name="friend": f"Hi, {name}!"  # noqa: E731
print(say_hi(), say_hi("Ana"))        # Hi, friend! Hi, Ana!

# NOTE: A lambda is a real function object - just without a proper name.
print("type:", type(add_lambda).__name__, "| name:", add_lambda.__name__)   # function | <lambda>

# GOTCHA: PEP 8 discourages `name = lambda ...`. If a function deserves a
#         name, use def - you get a real name in error messages and can add a
#         docstring. Lambdas are best as short, throwaway ARGUMENTS (below).


# =============================================================================
# 2. SORTING WITH key
# =============================================================================
print()
print("=" * 60)
print("2. Sorting with key")
print("=" * 60)

words = ["banana", "Kiwi", "apple", "cherry"]

# Default sort compares strings character by character using their code
# numbers, and ALL uppercase letters come before lowercase ones.
print("default     :", sorted(words))                  # ['Kiwi', 'apple', 'banana', 'cherry']

# key=str.lower -> compare the lowercase version of each word.
print("ignore case :", sorted(words, key=str.lower))   # ['apple', 'banana', 'cherry', 'Kiwi']

# key=len -> compare by length. Equal lengths keep their original order.
print("by length   :", sorted(words, key=len))         # ['Kiwi', 'apple', 'banana', 'cherry']
print("longest 1st :", sorted(words, key=len, reverse=True))

# Sorting tuples by a chosen position: a perfect job for a lambda.
students = [("Ana", 88), ("Ben", 95), ("Cy", 72), ("Dee", 88)]
by_score = sorted(students, key=lambda student: student[1])
print("by score    :", by_score)

# min() and max() accept key too.
print("top student :", max(students, key=lambda s: s[1]))   # ('Ben', 95)
print("shortest    :", min(words, key=len))                 # Kiwi

# list.sort() sorts IN PLACE and returns None.
numbers = [5, 2, 9, 1]
result = numbers.sort()
print("numbers.sort() returned", result, "-> numbers is now", numbers)
# GOTCHA: never write numbers = numbers.sort() - you'd lose the list!

# Multi-key sort: return a TUPLE from key. Tuples compare item by item.
# Here: highest score first (negate it), then name A-Z to break ties.
leaderboard = sorted(students, key=lambda s: (-s[1], s[0]))
print("leaderboard :", leaderboard)   # Ben 95, Ana 88, Dee 88, Cy 72


# =============================================================================
# 3. map() - TRANSFORM EVERY ITEM
# =============================================================================
print()
print("=" * 60)
print("3. map()")
print("=" * 60)

prices = [10, 20, 30]

doubled = map(lambda p: p * 2, prices)
print("map object  :", type(doubled).__name__)   # map - a lazy iterator, not a list
print("as a list   :", list(doubled))            # [20, 40, 60]

# GOTCHA: an iterator can only be consumed ONCE. It's empty now:
print("second time :", list(doubled))            # []

# map with a named function - no lambda needed.
print("as strings  :", list(map(str, prices)))   # ['10', '20', '30']

# Converting user-style input: "3 7 11" -> [3, 7, 11]
print("parse ints  :", list(map(int, "3 7 11".split())))

# map can walk several iterables in parallel (stops at the shortest).
print("pairwise sum:", list(map(lambda a, b: a + b, [1, 2, 3], [10, 20, 30])))


# =============================================================================
# 4. filter() - KEEP ONLY SOME ITEMS
# =============================================================================
print()
print("=" * 60)
print("4. filter()")
print("=" * 60)

numbers = [5, 12, 7, 20, 3, 8]
print("over 6      :", list(filter(lambda n: n > 6, numbers)))        # [12, 7, 20, 8]
print("evens       :", list(filter(lambda n: n % 2 == 0, numbers)))   # [12, 20, 8]

# filter(None, ...) keeps only TRUTHY items - great for dropping blanks.
raw_names = ["Ana", "", "Ben", "", "Cy"]
print("non-empty   :", list(filter(None, raw_names)))                 # ['Ana', 'Ben', 'Cy']

# A named function works just as well (and can hold more logic).
def is_valid_email(text):
    return "@" in text and "." in text.split("@")[-1]


emails = ["a@b.com", "broken", "x@y", "me@site.org"]
print("valid emails:", list(filter(is_valid_email, emails)))           # ['a@b.com', 'me@site.org']


# =============================================================================
# 5. COMPREHENSIONS VS map / filter
# =============================================================================
print()
print("=" * 60)
print("5. Comprehensions vs map/filter")
print("=" * 60)

# The same results, written as comprehensions (Day 13):
print([p * 2 for p in prices])                 # like map(lambda p: p * 2, prices)
print([n for n in numbers if n > 6])           # like filter(lambda n: n > 6, numbers)
print([n * n for n in numbers if n % 2 == 0])  # map AND filter in one go

# NOTE: Rule of thumb - if you'd need a lambda, a comprehension is usually
#       clearer. If you already have a function (str, int, len...), map is neat.


# =============================================================================
# 6. functools.reduce - FOLD A LIST INTO ONE VALUE
# =============================================================================
print()
print("=" * 60)
print("6. reduce()")
print("=" * 60)

values = [1, 2, 3, 4]

# reduce(function, iterable, initial) - the function receives the running
# result ("accumulator") and the next item, and returns the new accumulator.
product = reduce(lambda acc, n: acc * n, values, 1)
print("product     :", product)   # 1*1=1 -> 1*2=2 -> 2*3=6 -> 6*4=24

# Watching it work step by step:
def show_step(acc, n):
    print(f"   acc={acc:<3} n={n} -> {acc + n}")
    return acc + n


print("sum step by step:")
total = reduce(show_step, values, 0)
print("total       :", total)     # 10

# GOTCHA: with no initial value, an empty list raises TypeError.
try:
    reduce(lambda a, b: a + b, [])
except TypeError as error:
    print("empty reduce ->", error)
print("with initial:", reduce(lambda a, b: a + b, [], 0))   # 0

# PRO TIP: prefer built-ins when they exist - they're clearer and faster:
#          sum(), max(), min(), math.prod(), "".join(), any(), all()
import math

print("math.prod   :", math.prod(values))   # 24


# =============================================================================
# 7. functools.partial - PRE-FILL ARGUMENTS
# =============================================================================
print()
print("=" * 60)
print("7. partial()")
print("=" * 60)


def power(base, exponent):
    return base ** exponent


square = partial(power, exponent=2)   # exponent is now fixed to 2
cube = partial(power, exponent=3)
print("square(7)   :", square(7))     # 49
print("cube(2)     :", cube(2))       # 8

# Very handy with built-ins that take options:
from_binary = partial(int, base=2)
print("'1010' in binary =", from_binary("1010"))   # 10

# partial objects remember what they hold (useful for debugging):
print("square.func =", square.func.__name__, "| keywords =", square.keywords)


# =============================================================================
# 8. any() AND all()
# =============================================================================
print()
print("=" * 60)
print("8. any() and all()")
print("=" * 60)

scores = [72, 88, 95]
print("any over 90?  ", any(s > 90 for s in scores))    # True
print("all passing?  ", all(s >= 70 for s in scores))   # True
print("all over 80?  ", all(s > 80 for s in scores))    # False

password = "Secret123"
checks = [
    len(password) >= 8,
    any(ch.isdigit() for ch in password),
    any(ch.isupper() for ch in password),
]
print("strong password?", all(checks))                   # True

# The empty-collection rule:
print("any([]) =", any([]), "| all([]) =", all([]))      # False | True

# NOTE: Both short-circuit - any() stops at the first True, all() stops at the
#       first False. With a generator (no square brackets) that saves work.


# =============================================================================
# 9. PRO CORNER - operator, singledispatch, laziness and speed
# =============================================================================
# (This section uses imports and decorators - fine to skim for now.)
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

from operator import itemgetter, mul

# PRO TIP: itemgetter is a C-implemented, picklable alternative to lambda s: s[1]
print("itemgetter sort:", sorted(students, key=itemgetter(1)))
print("reduce with mul:", reduce(mul, values, 1))   # operator.mul instead of a lambda

# PRO TIP: singledispatch picks an implementation by the type of the first arg.
from functools import singledispatch


@singledispatch
def describe_value(value):
    return f"something else: {value!r}"


@describe_value.register
def _(value: int):
    return f"an integer: {value}"


@describe_value.register
def _(value: list):
    return f"a list with {len(value)} items"


for thing in (42, [1, 2, 3], "hi"):
    print(describe_value(thing))

# PRO TIP: laziness means map/filter can handle endless streams. Here we take
#          only the first 5 squares of an infinite counter.
from itertools import count, islice

print("first 5 squares:", list(islice(map(lambda n: n * n, count(1)), 5)))

# PRO TIP: measure, don't guess. A lambda adds a Python call per item, so
#          map(lambda) is usually slower than a comprehension; map with a C
#          built-in like str is competitive.
from timeit import timeit

data = list(range(1000))
t_map_lambda = timeit(lambda: list(map(lambda x: x * 2, data)), number=500)
t_comp = timeit(lambda: [x * 2 for x in data], number=500)
t_map_str = timeit(lambda: list(map(str, data)), number=500)
t_comp_str = timeit(lambda: [str(x) for x in data], number=500)
print(f"map(lambda) {t_map_lambda:.3f}s vs comprehension {t_comp:.3f}s")
print(f"map(str)    {t_map_str:.3f}s vs [str(x) ...]  {t_comp_str:.3f}s")
print("(Exact timings vary by machine and Python version.)")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- lambda args: expression  creates a small anonymous function")
print("- sorted/min/max take key= ; return a tuple for multi-key sorts")
print("- map transforms, filter selects - both return one-shot iterators")
print("- Comprehensions are often clearer than map/filter with lambda")
print("- reduce folds a list into one value (always give an initial value)")
print("- partial pre-fills arguments; any/all answer yes/no questions")
print("\nNext up: Day 18 - Recursion. See you there!")
