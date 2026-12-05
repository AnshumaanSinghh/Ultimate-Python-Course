"""
Day 06 - Conditionals
=====================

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
# 1. THE IF STATEMENT
# =============================================================================
print("=" * 60)
print("1. The if statement")
print("=" * 60)

temperature = 32

# if <condition>:      <- the keyword, a condition, and a COLON
#     <block>          <- indented lines run ONLY if the condition is True
if temperature > 30:
    print("It's hot!")
    print("Drink some water.")

print("This line always runs - it's not indented, so it's not in the block.")

# Change temperature to 20 and run again: the two indented lines are skipped.
temperature = 20
if temperature > 30:
    print("You won't see this, because 20 > 30 is False.")


# =============================================================================
# 2. INDENTATION DEFINES BLOCKS
# =============================================================================
print()
print("=" * 60)
print("2. Indentation defines blocks")
print("=" * 60)

is_weekend = True
if is_weekend:
    print("Inside the block (4 spaces in)")
    print("Still inside the block")
print("Outside: the block ends where the indentation stops")

# GOTCHA: mixing indentation levels breaks the code:
# if is_weekend:
#     print("four spaces")
#       print("six spaces")   # IndentationError: unexpected indent
# PRO TIP: configure your editor to insert 4 spaces when you press Tab.


# =============================================================================
# 3. ELSE AND ELIF
# =============================================================================
print()
print("=" * 60)
print("3. else and elif")
print("=" * 60)

age = 15
# else: runs when the if-condition is False. Exactly ONE of the two blocks runs.
if age >= 18:
    print("You can vote.")
else:
    print(f"You can vote in {18 - age} years.")

# elif = "else if". Python checks each condition from TOP to BOTTOM and runs
# only the FIRST block whose condition is True - then skips everything else.
score = 83
if score >= 90:
    grade = "A"
elif score >= 80:          # only checked if score >= 90 was False
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:                      # nothing above matched
    grade = "F"
print(f"Score {score} -> grade {grade}")

# GOTCHA: the ORDER matters. This version is buggy - can you see why?
score = 95
if score >= 70:
    buggy_grade = "C"      # 95 >= 70 is True, so we stop here...
elif score >= 90:
    buggy_grade = "A"      # ...and this line is never reached!
else:
    buggy_grade = "F"
print(f"Buggy order gives score 95 a {buggy_grade} (should be A!)")


# =============================================================================
# 4. COMBINING AND NESTING CONDITIONS
# =============================================================================
print()
print("=" * 60)
print("4. Combining and nesting conditions")
print("=" * 60)

age = 25
has_ticket = True

# Combine conditions with and / or / not (from Day 3).
if age >= 18 and has_ticket:
    print("Combined: Welcome to the concert!")

# Nesting: an if inside another if. Each level adds 4 more spaces.
if age >= 18:
    if has_ticket:
        print("Nested: Welcome!")
    else:
        print("Nested: Please buy a ticket.")
else:
    print("Nested: Sorry, adults only.")

# Chained comparisons keep range checks readable.
hour = 14
if 9 <= hour < 17:
    print(f"{hour}:00 is during office hours.")

# NOTE: Flat (combined) conditions are usually easier to read than deep
#       nesting. If you have more than 2-3 levels, look for a simpler shape.


# =============================================================================
# 5. TRUTHY AND FALSY VALUES
# =============================================================================
print()
print("=" * 60)
print("5. Truthy and falsy values")
print("=" * 60)

# Any value can be used as a condition. These are FALSY (act like False):
#   False, None, 0, 0.0, "" (empty string), and empty collections
# Everything else is TRUTHY.
username = ""
if username:                       # an empty string is falsy
    print(f"Hello, {username}!")
else:
    print("Hello, Guest!")

items_in_cart = 3
if items_in_cart:                  # any non-zero number is truthy
    print(f"You have {items_in_cart} items in your cart.")

middle_name = None
if not middle_name:                # None is falsy, so `not None` is True
    print("No middle name given.")

# Quick check of several values with bool():
print("bool(0) =", bool(0), "| bool(-1) =", bool(-1), "| bool('0') =", bool("0"))

# GOTCHA: `if value:` treats 0 the same as None. If 0 is a valid value
#         (e.g. a temperature of 0 degrees), test for None explicitly:
reading = 0
if reading is not None:
    print(f"Got a reading: {reading} degrees")   # runs, because 0 is not None


# =============================================================================
# 6. THE CONDITIONAL EXPRESSION (ONE-LINE IF)
# =============================================================================
print()
print("=" * 60)
print("6. The conditional expression")
print("=" * 60)

temperature = 31
# value_if_true  if  condition  else  value_if_false
weather = "hot" if temperature > 25 else "pleasant"
print(f"{temperature} degrees is {weather}.")

# Great inside f-strings for small choices like plurals:
count = 1
print(f"You have {count} new message{'' if count == 1 else 's'}.")
count = 5
print(f"You have {count} new message{'' if count == 1 else 's'}.")

# NOTE: Use this only for SIMPLE either/or choices. If you need several lines
#       or elif branches, a normal if block is clearer.


# =============================================================================
# 7. THE MATCH STATEMENT (PYTHON 3.10+)
# =============================================================================
print()
print("=" * 60)
print("7. The match statement")
print("=" * 60)

command = "N"

# match compares ONE value against several patterns, top to bottom.
match command.lower():             # normalise to lowercase first
    case "n" | "north":            # | means "or"
        message = "You walk north."
    case "s" | "south":
        message = "You walk south."
    case "quit" | "q":
        message = "Goodbye!"
    case _:                        # _ is the wildcard: matches anything else
        message = "Unknown command."
print(f"Command {command!r} -> {message}")

# A case can CAPTURE the value into a name and add a GUARD (an extra if).
status_code = 503
match status_code:
    case 200:
        status_text = "OK"
    case 404:
        status_text = "Not Found"
    case code if 500 <= code < 600:     # `code` captures the value, the guard checks it
        status_text = f"Server error ({code})"
    case _:
        status_text = "Something else"
print(f"Status {status_code} -> {status_text}")

# GOTCHA: a bare name in a case CAPTURES anything - it does NOT compare!
#   expected = 200
#   match status_code:
#       case expected:      # matches EVERY value and overwrites `expected`!


# =============================================================================
# 8. PASS - A PLACEHOLDER
# =============================================================================
print()
print("=" * 60)
print("8. pass")
print("=" * 60)

score = 120
if score > 100:
    pass          # a block can't be empty - pass means "do nothing (yet)"
else:
    print("Normal score")
print("pass let the program continue without doing anything for scores > 100.")


# =============================================================================
# 9. PRO CORNER
# =============================================================================
# (This section previews tuples, dicts and functions from later days.)
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

# --- Structural pattern matching: destructuring -----------------------------
point = (3, 0)
match point:
    case (0, 0):
        where = "the origin"
    case (x, 0):                  # matches any 2-item sequence whose 2nd item is 0
        where = f"on the x-axis at x={x}"
    case (0, y):
        where = f"on the y-axis at y={y}"
    case (x, y):
        where = f"at ({x}, {y})"
print(f"Point {point} is {where}")

event = {"type": "click", "x": 10, "y": 20}
match event:
    case {"type": "click", "x": x, "y": y}:     # mapping pattern (extra keys allowed)
        print(f"Click at ({x}, {y})")
    case {"type": "key", "key": key}:
        print(f"Key pressed: {key}")

value = 3.5
match value:
    case bool():                  # class patterns match by TYPE
        kind = "bool"             # (bool first - bool is a subclass of int!)
    case int() | float():
        kind = "number"
    case str():
        kind = "text"
    case _:
        kind = "something else"
print(f"{value!r} is a {kind}")

# --- Conditional expressions are lazy ---------------------------------------
numerator, denominator = 10, 0
safe_result = numerator / denominator if denominator else 0
print("Safe division result:", safe_result)   # the division never ran

# --- Truthiness protocol: __bool__ then __len__ -----------------------------
print("bool('') calls len('') == 0 ->", bool(""))

# --- Bytecode: an if is just a conditional jump -----------------------------
import dis

print("\nBytecode for: if x > 5: y = 1")
dis.dis("if x > 5: y = 1")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- if / elif / else choose which block runs; only the FIRST match runs")
print("- Blocks are defined by indentation (4 spaces) after a colon")
print("- Falsy: False, None, 0, 0.0, '' and empty collections")
print("- One-line choice: value = a if condition else b")
print("- match/case compares one value against patterns; _ is the default")
print("\nNext up: Day 07 - While Loops. See you there!")
