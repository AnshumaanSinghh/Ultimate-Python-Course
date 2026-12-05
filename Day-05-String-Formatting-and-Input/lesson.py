"""
Day 05 - String Formatting & Input
==================================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!
4. Set INTERACTIVE = True (just below) to type your own answers.

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

# When this is False, the lesson uses ready-made demo answers so it can run
# from start to finish without waiting for the keyboard.
INTERACTIVE = False  # set to True to type your own answers

# =============================================================================
# 1. WHY WE NEED FORMATTING
# =============================================================================
print("=" * 60)
print("1. Why we need formatting")
print("=" * 60)

name = "Maya"
age = 28

# The old way: + joins strings, but every number needs str() first. Messy!
print("My name is " + name + " and I am " + str(age) + " years old.")


# =============================================================================
# 2. F-STRINGS
# =============================================================================
print()
print("=" * 60)
print("2. f-strings")
print("=" * 60)

# Put f before the quote, and anything inside { } is replaced by its value.
print(f"My name is {name} and I am {age} years old.")

# Any expression works inside the braces - maths, method calls, and more.
print(f"Next year I will be {age + 1}.")
print(f"Shouting: {name.upper()}")
print(f"My name has {len(name)} letters.")

# You can store the result in a variable - it's just a normal string.
greeting = f"Hello, {name}!"
print(greeting)

# NOTE: To print an actual { or } inside an f-string, double it.
print(f"Use {{name}} in an f-string to insert a value. Here: {name}")


# =============================================================================
# 3. FORMAT SPECIFIERS - CONTROLLING HOW NUMBERS LOOK
# =============================================================================
print()
print("=" * 60)
print("3. Format specifiers")
print("=" * 60)

# Add a colon after the value, then a "format spec".
pi = 3.14159265
print(f"Default:          {pi}")
print(f"2 decimal places: {pi:.2f}")     # 3.14  (.2f = 2 digits after the point)
print(f"0 decimal places: {pi:.0f}")     # 3
print(f"4 decimal places: {pi:.4f}")     # 3.1416 (rounded, not cut off)

big = 1234567.891
print(f"Thousands:        {big:,}")      # 1,234,567.891
print(f"Money style:      ${big:,.2f}")  # $1,234,567.89
print(f"Underscores:      {1000000:_}")  # 1_000_000

ratio = 0.256
print(f"Percentage:       {ratio:.1%}")  # 25.6% (multiplies by 100 for you)

print(f"Zero padded:      {42:05d}")     # 00042 (d = whole number, width 5)
print(f"Always a sign:    {7:+} {-7:+}") # +7 -7
print(f"Scientific:       {123456:.2e}") # 1.23e+05
print(f"Binary/hex/octal: {255:b} {255:x} {255:o}")   # 11111111 ff 377

# GOTCHA: .2 without the f means 2 SIGNIFICANT digits, not 2 decimal places.
print(f"Careful:          {19.99:.2}")   # 2e+01


# =============================================================================
# 4. WIDTH AND ALIGNMENT
# =============================================================================
print()
print("=" * 60)
print("4. Width and alignment")
print("=" * 60)

# A number after the colon sets the MINIMUM width (in characters).
#   <  align left     >  align right     ^  centre
print(f"[{'left':<10}]")      # [left      ]
print(f"[{'right':>10}]")     # [     right]
print(f"[{'mid':^10}]")       # [   mid    ]
print(f"[{'mid':*^10}]")      # [***mid****]  a character before ^ is the FILL
print(f"[{42:10}]")           # [        42]  numbers align right by default
print(f"[{'text':10}]")       # [text      ]  text aligns left by default

# Alignment makes neat tables. Width and decimals combine: >10.2f
print()
print(f"{'Item':<10}{'Qty':>5}{'Price':>10}")
print("-" * 25)
print(f"{'Coffee':<10}{2:>5}{3.5:>10.2f}")
print(f"{'Bagel':<10}{12:>5}{1.25:>10.2f}")
print(f"{'Orange juice':<10}{1:>5}{4.0:>10.2f}")   # GOTCHA: width is a MINIMUM - long text overflows


# =============================================================================
# 5. THE = DEBUGGING SHORTCUT
# =============================================================================
print()
print("=" * 60)
print("5. The = debugging shortcut")
print("=" * 60)

total = 42
print(f"{total=}")             # total=42  - shows the name AND the value
print(f"{total * 2 = }")       # total * 2 = 84  - spaces around = are kept
print(f"{name=}")              # name='Maya'  - strings show their quotes
print(f"{pi=:.2f}")            # pi=3.14  - can be combined with a format spec


# =============================================================================
# 6. OLDER FORMATTING STYLES (SO YOU CAN READ OLD CODE)
# =============================================================================
print()
print("=" * 60)
print("6. Older formatting styles")
print("=" * 60)

# str.format() - placeholders {} are filled in order (or by name/number).
print("Hello, {}! You are {} years old.".format(name, age))
print("{0} and {1}, then {0} again".format("A", "B"))
print("Price: {price:.2f}".format(price=3.5))

# % formatting - the oldest style, borrowed from the C language.
print("Hello, %s! You are %d years old." % (name, age))
print("Pi is about %.3f" % pi)

# NOTE: All three produce the same text. Use f-strings in new code.


# =============================================================================
# 7. GETTING INPUT FROM THE USER
# =============================================================================
print()
print("=" * 60)
print("7. Getting input with input()")
print("=" * 60)

# input("prompt") shows the prompt, waits for Enter, and returns what was typed.
# NOTE: `if` runs the indented lines only when its condition is True. You'll
#       learn all about it tomorrow (Day 6) - for now, just read along.
if INTERACTIVE:
    user_name = input("What is your name? ")
    age_text = input("How old are you? ")
else:
    user_name = "Sam"          # demo answer used when INTERACTIVE is False
    age_text = "31"            # input() ALWAYS gives text, so the demo uses text too
    print("(demo mode - set INTERACTIVE = True to type your own answers)")

print(f"Nice to meet you, {user_name}!")
print("age_text is", type(age_text))         # <class 'str'> - even though it looks like a number!

# GOTCHA: age_text + 1 would crash with TypeError (str + int).
# Convert the text to a number before doing maths:
user_age = int(age_text)
print(f"In 10 years you will be {user_age + 10}.")

# float() for decimals:
height_text = "1.75"
height = float(height_text)
print(f"Height: {height:.2f} m = {height * 100:.0f} cm")


# =============================================================================
# 8. A SMALL INTERACTIVE PROGRAM - TIP CALCULATOR
# =============================================================================
print()
print("=" * 60)
print("8. Mini program: tip calculator")
print("=" * 60)

if INTERACTIVE:
    bill_text = input("Bill amount: $")
    tip_text = input("Tip percentage (e.g. 15): ")
    people_text = input("Number of people: ")
else:
    bill_text = "86.40"
    tip_text = "15"
    people_text = "3"

bill = float(bill_text)
tip_percent = float(tip_text)
people = int(people_text)

tip = bill * tip_percent / 100
grand_total = bill + tip
per_person = grand_total / people

print(f"{'Bill:':<14}${bill:>8.2f}")
print(f"{'Tip (' + tip_text + '%):':<14}${tip:>8.2f}")
print(f"{'Total:':<14}${grand_total:>8.2f}")
print(f"{'Each pays:':<14}${per_person:>8.2f}")
# NOTE: If someone types "abc" for the bill, float() raises a ValueError.
#       Day 22 (Exceptions) shows how to handle that gracefully.


# =============================================================================
# 9. PRO CORNER
# =============================================================================
# (This section uses imports and a function definition - covered on Days 14 and
#  19. Skim it now and come back later!)
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

import timeit
from datetime import date
from string import Template

# --- Nested (computed) format specs -----------------------------------------
width = 12
precision = 3
print(f"[{pi:{width}.{precision}f}]")          # [       3.142]
print(f"[{'centered':{'-'}^{width + 4}}]")     # fill and width computed at runtime

# --- Sign-aware padding and alternate forms ---------------------------------
print(f"[{-42:=8}]")                           # [-     42]  pad AFTER the sign
print(f"[{42: }] [{-42: }]")                   # space sign: columns line up
print(f"{255:#x} {255:#o} {5:#b}")             # 0xff 0o377 0b101

# --- Conversions: !r !s !a ---------------------------------------------------
word = "café"
print(f"str: {word!s} | repr: {word!r} | ascii: {word!a}")

# --- Objects format themselves with __format__ ------------------------------
launch = date(2026, 12, 2)
print(f"Date with strftime codes: {launch:%A, %d %B %Y}")
print("format() built-in:", format(1234.5, ",.2f"))

# --- Template strings for UNTRUSTED templates -------------------------------
user_template = Template("Hello $name, your order #$order is ready.")
print(user_template.safe_substitute(name="Sam", order=1042))
print(Template("Missing: $nothing").safe_substitute())   # leaves unknown fields alone

# --- Speed comparison -------------------------------------------------------
n = 100_000
setup = "name = 'Maya'; age = 28"
t_f = timeit.timeit("f'{name} is {age}'", setup=setup, number=n)
t_format = timeit.timeit("'{} is {}'.format(name, age)", setup=setup, number=n)
t_percent = timeit.timeit("'%s is %d' % (name, age)", setup=setup, number=n)
print(f"f-string {t_f:.4f}s | .format {t_format:.4f}s | % {t_percent:.4f}s  ({n:,} runs)")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- f-strings: f\"Hello {name}\" - any expression can go inside { }")
print("- Format specs after a colon: .2f  ,  .1%  05d  <10  >10  ^10")
print("- f\"{x=}\" prints the expression and its value - great for debugging")
print("- input() ALWAYS returns a string: convert with int() / float()")
print("- .format() and % are older styles - read them, write f-strings")
print("\nNext up: Day 06 - Conditionals. See you there!")
