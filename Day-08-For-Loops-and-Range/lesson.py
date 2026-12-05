"""
Day 08 - For Loops & Range
==========================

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
# 1. THE FOR LOOP
# =============================================================================
print("=" * 60)
print("1. The for loop")
print("=" * 60)

# for <variable> in <sequence>:
#     <block>      <- runs once for EACH item; the variable holds the current item
for letter in "Python":
    print("letter is", letter)

# NOTE: No counter, no condition to update - the loop ends by itself when the
#       sequence runs out of items. That's why for loops are less error-prone
#       than while loops for walking through things.

# The loop variable can have any name. Choose one that describes the item.
word = "hey"
for character in word:
    print(character.upper(), end=" ")   # H E Y
print()


# =============================================================================
# 2. RANGE - SEQUENCES OF NUMBERS
# =============================================================================
print()
print("=" * 60)
print("2. range()")
print("=" * 60)

# range(stop) -> 0, 1, ..., stop - 1   (stop is NOT included)
print("range(5):        ", end="")
for i in range(5):
    print(i, end=" ")              # 0 1 2 3 4
print()

# range(start, stop) -> start, ..., stop - 1
print("range(1, 6):     ", end="")
for i in range(1, 6):
    print(i, end=" ")              # 1 2 3 4 5
print()

# range(start, stop, step) -> jump by `step` each time
print("range(0, 20, 5): ", end="")
for i in range(0, 20, 5):
    print(i, end=" ")              # 0 5 10 15
print()

# A negative step counts DOWN (start must be bigger than stop).
print("range(10, 0, -2):", end="")
for i in range(10, 0, -2):
    print("", i, end="")           # 10 8 6 4 2
print()

# GOTCHA: range(10, 0) produces NOTHING - you can't count down with a positive step.
print("range(10, 0) produces nothing:", end="")
for i in range(10, 0):
    print("never printed", end="")
print(" (see?)")

# Repeat something N times. `_` means "I don't care about this variable".
for _ in range(3):
    print("Hip hip hooray!")

# range(len(text)) gives every valid index of a string.
text = "abc"
for i in range(len(text)):
    print(f"index {i} -> {text[i]}")
# NOTE: That works, but section 5 shows a cleaner way (enumerate).


# =============================================================================
# 3. LOOP PATTERNS: SUM, COUNT, FIND, BUILD
# =============================================================================
print()
print("=" * 60)
print("3. Loop patterns")
print("=" * 60)

# --- Sum: the accumulator pattern, now with for + range -------------------
total = 0
for number in range(1, 101):
    total += number
print("Sum of 1..100 =", total)                   # 5050

# --- Count how many items match -------------------------------------------
fruit = "banana"
count_a = 0
for ch in fruit:
    if ch == "a":
        count_a += 1
print(f"'a' appears {count_a} times in {fruit!r}")   # 3

# --- Find the largest (keep the "best so far") ---------------------------
digits = "4719"
largest = int(digits[0])           # start with the first item, not 0 (safer for negatives)
for d in digits:
    if int(d) > largest:
        largest = int(d)
print(f"Largest digit in {digits} is {largest}")    # 9

# --- Build a new string ---------------------------------------------------
shouted = ""
for ch in "hello":
    shouted += ch.upper() + "!"
print("Built:", shouted)                           # H!E!L!L!O!

# --- Reverse a string with a loop (prepend each character) --------------
original = "stressed"
backwards = ""
for ch in original:
    backwards = ch + backwards     # put each new character at the FRONT
print(f"{original} reversed is {backwards}")       # desserts


# =============================================================================
# 4. FOR WITH IF: FILTERING
# =============================================================================
print()
print("=" * 60)
print("4. Filtering inside a loop")
print("=" * 60)

sentence = "Loops Make Repetitive Tasks Easy"
capitals = ""
for ch in sentence:
    if ch.isupper():               # keep only uppercase letters
        capitals += ch
print("Capital letters:", capitals)                # LMRTE

evens = ""
for n in range(1, 21):
    if n % 2 == 0:
        evens += f"{n} "
print("Even numbers 1-20:", evens)


# =============================================================================
# 5. ENUMERATE - ITEM AND POSITION
# =============================================================================
print()
print("=" * 60)
print("5. enumerate()")
print("=" * 60)

# enumerate() gives you (index, item) pairs. Two loop variables catch them.
for index, letter in enumerate("abc"):
    print(index, letter)

# start=1 makes the numbering human-friendly.
steps = "ABC"
for number, step in enumerate(steps, start=1):
    print(f"Step {number}: {step}")


# =============================================================================
# 6. ZIP - TWO SEQUENCES SIDE BY SIDE
# =============================================================================
print()
print("=" * 60)
print("6. zip()")
print("=" * 60)

# zip() pairs up items from each sequence: first with first, second with second...
for a, b in zip("abc", "xyz"):
    print(a + b, end=" ")          # ax by cz
print()

# Compare two strings position by position.
guess = "crane"
answer = "crate"
feedback = ""
for g, a in zip(guess, answer):
    feedback += "=" if g == a else "x"
print(f"{guess} vs {answer}: {feedback}")          # ===x=

# GOTCHA: zip stops at the SHORTEST sequence - extra items are silently dropped.
for a, b in zip("abcdef", "12"):
    print(a, b, end=" | ")         # a 1 | b 2 |
print()


# =============================================================================
# 7. NESTED LOOPS
# =============================================================================
print()
print("=" * 60)
print("7. Nested loops")
print("=" * 60)

# The inner loop runs COMPLETELY for each single iteration of the outer loop.
print("Multiplication table:")
for row in range(1, 6):
    for col in range(1, 6):
        print(f"{row * col:4}", end="")    # :4 = width 4, so columns line up
    print()                                # new line AFTER each row (outer loop level)

print("\nTriangle:")
for row in range(1, 5):
    line = ""
    for _ in range(row):           # row 1 -> 1 star, row 2 -> 2 stars, ...
        line += "*"
    print(line)
# NOTE: "*" * row would do the inner loop's job in one step - but nested loops
#       are the general tool for grids, boards and combinations.

print("\nAll two-letter combinations of 'ab' and 'xy':")
for first in "ab":
    for second in "xy":
        print(first + second, end=" ")     # ax ay bx by
print()


# =============================================================================
# 8. BREAK, CONTINUE AND ELSE IN FOR LOOPS
# =============================================================================
print()
print("=" * 60)
print("8. break, continue and else")
print("=" * 60)

# break: stop at the first space.
print("First word: ", end="")
for ch in "hello world":
    if ch == " ":
        break
    print(ch, end="")
print()

# continue: skip even numbers.
print("Odd numbers 1-9: ", end="")
for n in range(1, 10):
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()

# else: runs only if the loop finished WITHOUT break - perfect for searches.
for word in ("rhythm", "python"):          # a tuple (Day 10) lets us test two words
    for ch in word:
        if ch in "aeiou":
            print(f"{word}: first vowel is {ch!r}")
            break
    else:
        print(f"{word}: no vowels at all!")

# NOTE: break only exits the INNERMOST loop it's in.


# =============================================================================
# 9. PRO CORNER
# =============================================================================
# (This section uses imports, functions and try/except from later days.
#  Skim it now and come back once you've met them!)
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

import itertools
import sys
import timeit

# --- The iterator protocol: what a for loop really does ---------------------
iterator = iter("hi")              # for calls iter() on the sequence...
print("next ->", next(iterator))   # ...then next() over and over
print("next ->", next(iterator))
try:
    next(iterator)
except StopIteration:              # ...until StopIteration ends the loop
    print("StopIteration -> the loop ends")

# --- range is lazy, tiny, and does maths instead of scanning ---------------
huge = range(10**12)
print("len(range(10**12)) =", len(huge))
print("bytes used:", sys.getsizeof(huge))
print("10**11 in range(10**12):", 10**11 in huge, "(instant - no scanning)")
print("range(0, 100, 7)[3] =", range(0, 100, 7)[3])    # indexing works: 21
print("range(10)[::-1] =", range(10)[::-1])            # slicing returns a new range

# --- zip(strict=True) catches length mismatches (3.10+) --------------------
try:
    for a, b in zip("abc", "12", strict=True):
        pass
except ValueError as error:
    print("strict zip:", error)

# --- itertools: nested loops and chains without nesting --------------------
pairs = ""
for x, y in itertools.product("ab", "12"):    # same as two nested loops
    pairs += x + y + " "
print("product:", pairs)
print("chain:", "".join(itertools.chain("abc", "def")))

# --- reversed() walks backwards without building a copy --------------------
print("reversed:", "".join(reversed("stressed")))

# --- The loop variable leaks after the loop --------------------------------
for leaked in range(3):
    pass
print("loop variable after the loop:", leaked)        # 2

# --- Speed: direct iteration vs index-based ------------------------------
s = "x" * 10_000


def by_index():
    count = 0
    for i in range(len(s)):
        if s[i] == "x":
            count += 1
    return count


def direct():
    count = 0
    for ch in s:
        if ch == "x":
            count += 1
    return count


print(f"range(len()): {timeit.timeit(by_index, number=100):.4f}s | "
      f"direct: {timeit.timeit(direct, number=100):.4f}s | "
      f"s.count(): {timeit.timeit(lambda: s.count('x'), number=100):.4f}s")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- for runs its block once per item of a sequence")
print("- range(start, stop, step) makes numbers; stop is excluded")
print("- enumerate() adds positions; zip() pairs up sequences")
print("- Nested loops: the inner loop runs fully for each outer iteration")
print("- break / continue / else work in for loops just like in while loops")
print("\nNext up: Day 09 - Lists. See you there!")
