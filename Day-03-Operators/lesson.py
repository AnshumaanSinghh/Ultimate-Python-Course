"""
Day 03 - Operators
==================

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
# 1. ARITHMETIC OPERATORS
# =============================================================================
print("=" * 60)
print("1. Arithmetic operators")
print("=" * 60)

a = 17
b = 5

print("a + b  =", a + b)     # 22  addition
print("a - b  =", a - b)     # 12  subtraction
print("a * b  =", a * b)     # 85  multiplication
print("a / b  =", a / b)     # 3.4 division -> ALWAYS a float
print("a // b =", a // b)    # 3   floor division -> whole groups, rounded DOWN
print("a % b  =", a % b)     # 2   modulo -> the REMAINDER after dividing
print("a ** 2 =", a ** 2)    # 289 exponent -> a to the power of 2

# GOTCHA: "/" gives a float even when the answer is a whole number.
print("10 / 2 =", 10 / 2)    # 5.0 (not 5)

# Mixing int and float gives a float.
print("3 + 0.5 =", 3 + 0.5)  # 3.5

# --- // and % work as a team -------------------------------------------------
# Split 135 minutes into hours and leftover minutes.
total_minutes = 135
hours = total_minutes // 60      # how many WHOLE hours?   2
minutes = total_minutes % 60     # how many minutes LEFT?  15
print(total_minutes, "minutes =", hours, "h", minutes, "min")

# --- % for "is it even?" -----------------------------------------------------
# An even number divided by 2 leaves NO remainder.
print("8 % 2 =", 8 % 2)          # 0 -> even
print("7 % 2 =", 7 % 2)          # 1 -> odd

# --- % to get the last digit -------------------------------------------------
print("Last digit of 2026:", 2026 % 10)     # 6
print("2026 without its last digit:", 2026 // 10)   # 202

# --- ** for powers and roots -------------------------------------------------
print("2 ** 10 =", 2 ** 10)      # 1024
print("Square root of 81:", 81 ** 0.5)      # 9.0 (power of one half)


# =============================================================================
# 2. COMPARISON OPERATORS
# =============================================================================
print()
print("=" * 60)
print("2. Comparison operators")
print("=" * 60)

# Every comparison produces a bool: True or False.
print("5 == 5 :", 5 == 5)        # True  equal to
print("5 != 3 :", 5 != 3)        # True  not equal to
print("3 < 5  :", 3 < 5)         # True  less than
print("3 > 5  :", 3 > 5)         # False greater than
print("5 <= 5 :", 5 <= 5)        # True  less than OR equal
print("4 >= 5 :", 4 >= 5)        # False greater than OR equal

# You can store the answer in a variable - it's just a bool value.
age = 25
is_adult = age >= 18
print("is_adult:", is_adult)     # True

# Chained comparisons read like maths.
print("18 <= age < 65:", 18 <= age < 65)    # True

# int and float compare by VALUE.
print("1 == 1.0:", 1 == 1.0)     # True

# Strings compare character by character, using each character's code number.
print('"apple" < "banana":', "apple" < "banana")   # True
print('"Zebra" < "apple":', "Zebra" < "apple")     # True (uppercase codes are smaller!)
print('"10" < "9":', "10" < "9")                   # True - text, not numbers! "1" < "9"

# GOTCHA: one "=" ASSIGNS, two "==" COMPARE.
# if age = 25:      <- SyntaxError
# if age == 25:     <- correct


# =============================================================================
# 3. LOGICAL OPERATORS
# =============================================================================
print()
print("=" * 60)
print("3. Logical operators")
print("=" * 60)

has_ticket = True
is_vip = False

print("has_ticket and is_vip:", has_ticket and is_vip)   # False - needs BOTH
print("has_ticket or is_vip :", has_ticket or is_vip)    # True  - needs ONE
print("not is_vip           :", not is_vip)              # True  - flips it

# Combine comparisons into one condition.
temperature = 22
is_sunny = True
good_for_picnic = temperature > 18 and temperature < 30 and is_sunny
print("Good for a picnic?", good_for_picnic)             # True

# Truth table for `and` / `or`:
print("True and False =", True and False)    # False
print("True or False  =", True or False)     # True
print("False or False =", False or False)    # False

# --- Short-circuit evaluation ------------------------------------------------
# Python stops evaluating as soon as the answer is known.
count = 0
# Because `count != 0` is False, Python never runs `10 / count`
# (which would crash with ZeroDivisionError).
safe = count != 0 and 10 / count > 1
print("Safe check with count = 0:", safe)    # False, and no crash!


# =============================================================================
# 4. ASSIGNMENT OPERATORS
# =============================================================================
print()
print("=" * 60)
print("4. Assignment operators")
print("=" * 60)

score = 10
score += 5      # same as: score = score + 5   -> 15
print("after += 5 :", score)
score -= 3      # same as: score = score - 3   -> 12
print("after -= 3 :", score)
score *= 2      # same as: score = score * 2   -> 24
print("after *= 2 :", score)
score //= 5     # same as: score = score // 5  -> 4
print("after //= 5:", score)
score **= 3     # same as: score = score ** 3  -> 64
print("after **= 3:", score)
score %= 10     # same as: score = score % 10  -> 4
print("after %= 10:", score)
score /= 2      # same as: score = score / 2   -> 2.0 (a float now!)
print("after /= 2 :", score)

# NOTE: += works on strings too - it joins text.
message = "Hello"
message += ", World"
print(message)                    # Hello, World

# GOTCHA: Python has no ++ or -- operators. Use += 1 and -= 1.


# =============================================================================
# 5. IDENTITY AND MEMBERSHIP OPERATORS
# =============================================================================
print()
print("=" * 60)
print("5. Identity (is) and membership (in)")
print("=" * 60)

# `is` asks: are these the SAME object? Use it to check for None.
result = None
print("result is None:", result is None)            # True
print("result is not None:", result is not None)    # False

# `in` asks: is this INSIDE that? For strings it looks for a substring.
email = "student@example.com"
print('"@" in email:', "@" in email)                # True
print('"gmail" in email:', "gmail" in email)        # False
print('"spam" not in email:', "spam" not in email)  # True

# Membership is case-sensitive.
print('"Example" in email:', "Example" in email)    # False


# =============================================================================
# 6. OPERATOR PRECEDENCE
# =============================================================================
print()
print("=" * 60)
print("6. Operator precedence")
print("=" * 60)

print("2 + 3 * 4   =", 2 + 3 * 4)       # 14 -> * before +
print("(2 + 3) * 4 =", (2 + 3) * 4)     # 20 -> parentheses first
print("2 ** 3 ** 2 =", 2 ** 3 ** 2)     # 512 -> ** groups RIGHT to left: 2 ** 9
print("-2 ** 2     =", -2 ** 2)         # -4 GOTCHA: means -(2 ** 2)
print("(-2) ** 2   =", (-2) ** 2)       # 4
print("10 - 4 - 3  =", 10 - 4 - 3)      # 3 -> other operators go LEFT to right

# `not` beats `and`, and `and` beats `or`:
print("True or False and False =", True or False and False)    # True
print("(True or False) and False =", (True or False) and False)  # False

# NOTE: Parentheses never hurt. Use them to make your intention obvious.
average = (80 + 90 + 70) / 3
print("Average:", average)              # 80.0


# =============================================================================
# 7. PRO CORNER
# =============================================================================
# (Some tools here - import, functions from modules - are covered on Day 19.)
print()
print("=" * 60)
print("7. Pro corner")
print("=" * 60)

import math
import operator

# --- and/or return one of their OPERANDS, not just True/False ---------------
nickname = ""
username = "pythonista"
print("nickname or username ->", nickname or username)   # pythonista
print("0 or None or 'default' ->", 0 or None or "default")
print("'a' and 'b' ->", "a" and "b")                     # b (both truthy -> last)
print("0 and 1/0 ->", 0 and 1 / 0)                       # 0 (right side skipped)

# --- Floor division and modulo with negatives -------------------------------
print("-7 // 2 =", -7 // 2)        # -4 (rounds DOWN, towards negative infinity)
print("-7 % 2  =", -7 % 2)         # 1  (result takes the sign of the divisor)
print("divmod(-7, 2) =", divmod(-7, 2))
print("int(-7 / 2) =", int(-7 / 2))  # -3 (truncation, like C/Java)
# Wrap-around maths: 3 hours before 1 o'clock on a 12-hour clock:
print("Clock: (1 - 3) % 12 =", (1 - 3) % 12)   # 10

# --- Comparing floats safely ------------------------------------------------
print("0.1 + 0.2 == 0.3:", 0.1 + 0.2 == 0.3)                  # False
print("math.isclose:", math.isclose(0.1 + 0.2, 0.3))          # True

# --- Bitwise operators (work on binary digits) ------------------------------
print("bin(12) =", bin(12), "| bin(10) =", bin(10))
print("12 & 10 =", 12 & 10)        # 8   (1100 AND 1010 = 1000)
print("12 | 10 =", 12 | 10)        # 14  (1100 OR  1010 = 1110)
print("12 ^ 10 =", 12 ^ 10)        # 6   (1100 XOR 1010 = 0110)
print("1 << 5  =", 1 << 5)         # 32  (same as 2 ** 5)
print("Is 7 odd? 7 & 1 =", 7 & 1)  # 1 -> odd

# --- The walrus operator := assigns inside an expression (Python 3.8+) ------
text = "operators are everywhere"
if (length := len(text)) > 10:
    print("Long text with", length, "characters")

# --- Operators are really method calls --------------------------------------
print("(3).__add__(4) =", (3).__add__(4))       # what 3 + 4 does under the hood
print("operator.mul(6, 7) =", operator.mul(6, 7))

# --- Constant folding: the compiler pre-computes constant maths -------------
import dis

print("\nBytecode for: seconds = 24 * 60 * 60")
dis.dis("seconds = 24 * 60 * 60")   # look for LOAD_CONST 86400 - no multiplying at runtime!


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Arithmetic: + - * / // % **   ('/' always returns a float)")
print("- Comparisons return True/False and can be chained: 1 < x < 10")
print("- and / or / not combine conditions and short-circuit")
print("- x += 1 is shorthand for x = x + 1 (there is no x++)")
print("- 'in' tests membership; 'is' tests identity (use it for None)")
print("- Precedence: () then ** then * / // % then + - then comparisons, not, and, or")
print("\nNext up: Day 04 - Strings. See you there!")
