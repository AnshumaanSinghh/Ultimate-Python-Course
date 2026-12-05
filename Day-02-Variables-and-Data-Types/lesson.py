"""
Day 02 - Variables & Data Types
===============================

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

# =============================================================================
# 1. WHAT IS A VARIABLE?
# =============================================================================
print("=" * 60)
print("1. What is a variable?")
print("=" * 60)

# A variable is a NAME that refers to a VALUE.
# The = sign means "assign": make the name on the left refer to the value on
# the right. It does NOT mean "equals" like in maths.
age = 25
print(age)                      # 25  -> print shows the VALUE, not the name

# Python always works out the RIGHT side first, then attaches the name.
minutes_per_day = 24 * 60       # 24 * 60 is calculated first (1440)
print(minutes_per_day)          # 1440

# A variable can be used anywhere you'd use the value itself.
print("Minutes in a week:", minutes_per_day * 7)   # 10080


# =============================================================================
# 2. REASSIGNING VARIABLES
# =============================================================================
print()
print("=" * 60)
print("2. Reassigning variables")
print("=" * 60)

score = 10
print("Starting score:", score)          # 10

# The right side uses the CURRENT value (10), adds 5, then score refers to 15.
score = score + 5
print("After a bonus:", score)           # 15

# Reassigning simply moves the label to a new value. The old value is dropped.
score = 0
print("After a reset:", score)           # 0

# Several assignments on one line - the values are matched up left to right.
x, y, z = 1, 2, 3
print("x, y, z =", x, y, z)              # 1 2 3

# Give several names the same value at once.
wins = losses = 0
print("wins:", wins, "losses:", losses)  # 0 0


# =============================================================================
# 3. NAMING RULES AND CONVENTIONS
# =============================================================================
print()
print("=" * 60)
print("3. Naming rules and conventions")
print("=" * 60)

# GOOD names: lowercase words joined by underscores ("snake_case").
first_name = "Grace"
total_price = 49.95
level2 = "unlocked"            # digits are fine - just not at the START
_hidden = "leading underscore is allowed"

# Constants: by convention, ALL CAPS means "please don't change this".
# Python doesn't enforce it - it's a promise between programmers.
MAX_PLAYERS = 4
PI = 3.14159

print(first_name, total_price, level2, MAX_PLAYERS, PI)

# Names are CASE-SENSITIVE: these are three different variables.
color = "red"
Color = "green"
COLOR = "blue"
print(color, Color, COLOR)     # red green blue

# These would all be errors (so they are commented out):
# 2nd_place = "silver"   # SyntaxError - can't start with a digit
# my-score = 10          # SyntaxError - "-" means minus
# class = "Python"       # SyntaxError - "class" is a reserved keyword

# GOTCHA: you CAN use names like `print`, `str` or `type` as variables, but then
#         the built-in function is hidden! Never do:   print = "oops"


# =============================================================================
# 4. THE CORE DATA TYPES
# =============================================================================
print()
print("=" * 60)
print("4. The core data types")
print("=" * 60)

count = 42              # int   - whole numbers (positive, negative or zero)
temperature = -3.5      # float - numbers with a decimal point
greeting = "Hello"      # str   - text, always inside quotes
is_raining = False      # bool  - only two values: True or False (capitalised!)
winner = None           # None  - means "no value" / "nothing here yet"

# type() tells you the type of any value.
print(count, "->", type(count))              # <class 'int'>
print(temperature, "->", type(temperature))  # <class 'float'>
print(greeting, "->", type(greeting))        # <class 'str'>
print(is_raining, "->", type(is_raining))    # <class 'bool'>
print(winner, "->", type(winner))            # <class 'NoneType'>

# NOTE: A number with a decimal point is ALWAYS a float, even if it's whole.
print(type(2.0))        # <class 'float'>
print(type(2))          # <class 'int'>

# Underscores make big numbers readable. Python ignores them.
population = 8_100_000_000
print("World population:", population)       # 8100000000

# Scientific notation: 1.5e3 means 1.5 x 10 to the power 3.
distance = 1.5e3
print("1.5e3 =", distance)                   # 1500.0

# GOTCHA: "42" (with quotes) is TEXT, 42 (without quotes) is a NUMBER.
print(type("42"), type(42))


# =============================================================================
# 5. DYNAMIC TYPING
# =============================================================================
print()
print("=" * 60)
print("5. Dynamic typing")
print("=" * 60)

# The NAME has no fixed type. Only the VALUE does.
thing = 10
print("thing is", thing, type(thing))        # int
thing = "ten"
print("thing is", thing, type(thing))        # str
thing = 10.0
print("thing is", thing, type(thing))        # float

# NOTE: This flexibility is convenient, but changing a variable's type halfway
#       through a program usually makes code confusing. Keep types consistent.
# PRO TIP: Type hints (Day 39) like `age: int = 25` document your intent, and
#          tools such as mypy can check them - Python itself ignores them.


# =============================================================================
# 6. TYPE CONVERSION
# =============================================================================
print()
print("=" * 60)
print("6. Type conversion")
print("=" * 60)

# int(), float(), str() and bool() create a NEW value of that type.
text_number = "42"
real_number = int(text_number)          # "42" -> 42
print(real_number + 8)                  # 50   (maths works now)
print(text_number + "8")                # 428  (joining TEXT - not maths!)

print(float("3.75"))                    # 3.75
print(str(100) + " percent")            # 100 percent
print(float(7))                         # 7.0

# int() on a float TRUNCATES: it chops off everything after the decimal point.
print(int(9.99))                        # 9   (not 10!)
print(int(-9.99))                       # -9  (towards zero)
print(round(9.99))                      # 10  (round() rounds to the nearest)
print(round(3.14159, 2))                # 3.14 (round to 2 decimal places)

# int() can't convert text that contains a decimal point...
# print(int("3.5"))                     # ValueError: invalid literal for int()
# ...so convert to float first:
print(int(float("3.5")))                # 3

# bool(): zero and empty values are False, everything else is True.
print(bool(0), bool(0.0), bool(""), bool(None))     # False False False False
print(bool(1), bool(-5), bool("hi"), bool(" "))     # True True True True
print(bool("False"))  # True  GOTCHA: any NON-EMPTY string is True!

# Converting the other way: True becomes 1, False becomes 0.
print(int(True), int(False))            # 1 0
print(str(True))                        # True (as text)


# =============================================================================
# 7. PRO CORNER - OBJECTS, IDENTITY AND NUMBERS UNDER THE HOOD
# =============================================================================
# (This section uses `is`, `==` and `import`, which are covered properly on
#  Days 3 and 19. Skim it now and come back later!)
print()
print("=" * 60)
print("7. Pro corner")
print("=" * 60)

import sys
from decimal import Decimal
from fractions import Fraction

# --- Names are references, not boxes --------------------------------------
a = "shared value"
b = a                                   # b now refers to the SAME object as a
print("a is b:", a is b)                # True - same object
print("same id:", id(a) == id(b))       # True - id() is the object's identity

# --- The small-integer cache ----------------------------------------------
# CPython pre-builds the ints -5..256 and reuses them. We use int("...") so the
# values are created at RUNTIME (equal constants written in one file may be
# merged by the compiler, which would hide the effect).
small_1 = int("256")
small_2 = int("256")
big_1 = int("257")
big_2 = int("257")
print("int('256') is int('256'):", small_1 is small_2)   # True  (cached)
print("int('257') is int('257'):", big_1 is big_2)       # False (two objects)
print("but they are equal:", big_1 == big_2)             # True
# PRO TIP: Never use `is` to compare numbers or strings - use ==. Reserve `is`
#          for singletons: `if value is None:`.

# --- String interning -----------------------------------------------------
s1 = "hello world!"
part = "hello world"
s2 = part + "!"                          # built at runtime -> a new object
print("equal:", s1 == s2, "| same object:", s1 is s2)    # True | False
print("after sys.intern:", sys.intern(s1) is sys.intern(s2))  # True

# --- Integers never overflow ----------------------------------------------
huge = 2 ** 200
print("2 ** 200 =", huge)
print("bytes for 1:", sys.getsizeof(1), "| bytes for 2**200:", sys.getsizeof(huge))

# --- Floats are binary approximations -------------------------------------
print("0.1 + 0.2 =", 0.1 + 0.2)                          # 0.30000000000000004
print("Decimal:", Decimal("0.1") + Decimal("0.2"))       # 0.3 exactly
print("Fraction:", Fraction(1, 3) + Fraction(1, 6))      # 1/2 exactly
# GOTCHA: Decimal(0.1) (from a float) carries the float's error with it.
print("Decimal(0.1) =", Decimal(0.1))
print("Max float:", sys.float_info.max)

# --- bool is a subclass of int --------------------------------------------
print("True + True =", True + True)                      # 2
print("isinstance(True, int):", isinstance(True, int))   # True


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- A variable is a name that refers to a value; = means 'assign'")
print("- Use snake_case names; CAPS for constants; no leading digits or keywords")
print("- Core types: int, float, str, bool, None - check them with type()")
print("- Python is dynamically typed: names can refer to any type")
print("- Convert with int(), float(), str(), bool(); int() truncates decimals")
print("\nNext up: Day 03 - Operators. See you there!")
