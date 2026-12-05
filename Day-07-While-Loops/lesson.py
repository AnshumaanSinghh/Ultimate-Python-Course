"""
Day 07 - While Loops
====================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!
4. Set INTERACTIVE = True (just below) to play the guessing game yourself.

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

INTERACTIVE = False  # set to True to type your own answers

# =============================================================================
# 1. THE BASIC WHILE LOOP
# =============================================================================
print("=" * 60)
print("1. The basic while loop")
print("=" * 60)

# while <condition>:
#     <block>        <- repeats as long as the condition is True
count = 1                     # START: set up the variable the condition uses
while count <= 5:             # CHECK: tested before EVERY repetition
    print("count is", count)
    count += 1                # CHANGE: move towards making the condition False
print("Loop finished. count is now", count)   # 6 - that's why the loop stopped

# NOTE: Every while loop needs those three parts: start, check, change.


# =============================================================================
# 2. COUNTING PATTERNS
# =============================================================================
print()
print("=" * 60)
print("2. Counting patterns")
print("=" * 60)

# Counting down:
countdown = 5
while countdown > 0:
    print(countdown, end=" ")  # end=" " keeps everything on one line
    countdown -= 1
print("Liftoff!")

# Counting in steps of 10:
value = 0
while value <= 50:
    print(value, end=" ")
    value += 10
print()                        # finish the line

# Counting how many steps something takes: how many times can we halve 1000
# before it drops below 1?
amount = 1000
halvings = 0                   # a COUNTER
while amount >= 1:
    amount /= 2
    halvings += 1
print(f"1000 can be halved {halvings} times before dropping below 1")   # 10


# =============================================================================
# 3. THE ACCUMULATOR PATTERN
# =============================================================================
print()
print("=" * 60)
print("3. The accumulator pattern")
print("=" * 60)

# An ACCUMULATOR collects a result as the loop runs.
n = 100
total = 0                      # start "empty" - BEFORE the loop
number = 1
while number <= n:
    total += number            # add the current number to the running total
    number += 1
print(f"Sum of 1..{n} = {total}")                # 5050

# Accumulating a product (start at 1, not 0 - anything times 0 is 0!).
k = 5
factorial = 1
step = 1
while step <= k:
    factorial *= step
    step += 1
print(f"{k}! = {factorial}")                      # 120

# Accumulating a string.
stars = ""
while len(stars) < 10:
    stars += "*"
print("Built a string:", stars)

# GOTCHA: if you put `total = 0` INSIDE the loop, it resets every time and
#         you'd end up with just the last number.


# =============================================================================
# 4. INFINITE LOOPS
# =============================================================================
print()
print("=" * 60)
print("4. Infinite loops")
print("=" * 60)

# This loop would never end, because `count` never changes - so it's commented out.
# count = 1
# while count <= 5:
#     print(count)            # prints 1 forever...
#
# If your program ever gets stuck like this, press Ctrl + C to stop it.
print("Infinite loop example is commented out. Ctrl + C stops a stuck program.")

# A safety net: cap the number of iterations when you're not sure.
attempts = 0
MAX_ATTEMPTS = 1000
x = 1
while x != 0 and attempts < MAX_ATTEMPTS:    # x never becomes 0, but the cap saves us
    x += 2
    attempts += 1
print(f"Stopped safely after {attempts} attempts")


# =============================================================================
# 5. BREAK - LEAVE THE LOOP NOW
# =============================================================================
print()
print("=" * 60)
print("5. break")
print("=" * 60)

# `while True` loops forever... unless something inside it says `break`.
number = 1
while True:
    if number * number > 50:
        break                  # exit the loop immediately
    number += 1
print(f"First number whose square is over 50: {number}")   # 8

# break skips the rest of the block AND any future iterations.
word = "programming"
position = 0
while position < len(word):
    if word[position] == "g":
        print(f"Found the first 'g' at index {position}")
        break
    position += 1


# =============================================================================
# 6. CONTINUE - SKIP TO THE NEXT ITERATION
# =============================================================================
print()
print("=" * 60)
print("6. continue")
print("=" * 60)

number = 0
print("Numbers 1-10 except multiples of 3: ", end="")
while number < 10:
    number += 1                # update FIRST...
    if number % 3 == 0:
        continue               # ...then skip - otherwise we'd loop forever!
    print(number, end=" ")
print()

# Skip vowels while building a new string.
text = "while loops"
index = 0
no_vowels = ""
while index < len(text):
    letter = text[index]
    index += 1
    if letter in "aeiou":
        continue
    no_vowels += letter
print(f"{text!r} without vowels -> {no_vowels!r}")


# =============================================================================
# 7. THE LOOP ELSE CLAUSE
# =============================================================================
print()
print("=" * 60)
print("7. Loop else")
print("=" * 60)

# The else block runs ONLY if the loop ends WITHOUT a break.
n = 29
divisor = 2
while divisor < n:
    if n % divisor == 0:
        print(f"{n} is divisible by {divisor}, so it's not prime")
        break
    divisor += 1
else:                          # no break happened -> no divisor was found
    print(f"{n} is prime")

n = 91
divisor = 2
while divisor < n:
    if n % divisor == 0:
        print(f"{n} is divisible by {divisor}, so it's not prime")
        break                  # break -> the else block is skipped
    divisor += 1
else:
    print(f"{n} is prime")


# =============================================================================
# 8. INPUT VALIDATION AND A GUESSING GAME
# =============================================================================
print()
print("=" * 60)
print("8. Input validation and a guessing game")
print("=" * 60)

# Keep asking until the answer is valid.
if INTERACTIVE:
    age_text = input("Enter your age: ")
    while not age_text.isdigit():           # isdigit() is True only for 0-9 characters
        print("Please enter a whole number, like 25.")
        age_text = input("Enter your age: ")
else:
    age_text = "25"
print(f"Valid age received: {int(age_text)}")

# Guessing game. In demo mode the COMPUTER plays, using a clever strategy
# called binary search: always guess the middle of the remaining range.
secret = 73
low = 1
high = 100
guesses = 0
print("I'm thinking of a number from 1 to 100...")
while True:
    if INTERACTIVE:
        guess_text = input("Your guess: ")
        if not guess_text.isdigit():
            print("Numbers only, please!")
            continue                        # ask again without counting this guess
        guess = int(guess_text)
    else:
        guess = (low + high) // 2           # the middle of what's left
        print(f"Guess: {guess}")
    guesses += 1
    if guess < secret:
        print("  Too low!")
        low = guess + 1
    elif guess > secret:
        print("  Too high!")
        high = guess - 1
    else:
        print(f"  Correct! Found {secret} in {guesses} guesses.")
        break
# PRO TIP: binary search needs at most 7 guesses for 1-100, because each guess
#          halves the range: 100 -> 50 -> 25 -> 13 -> 7 -> 4 -> 2 -> 1.


# =============================================================================
# 9. DIGIT TRICKS WITH // AND %
# =============================================================================
print()
print("=" * 60)
print("9. Digit tricks")
print("=" * 60)

# number % 10 gives the LAST digit; number // 10 REMOVES the last digit.
original = 12345
remaining = original
reversed_number = 0
while remaining > 0:
    last_digit = remaining % 10
    reversed_number = reversed_number * 10 + last_digit
    remaining //= 10
print(f"{original} reversed is {reversed_number}")    # 54321


# =============================================================================
# 10. PRO CORNER
# =============================================================================
# (This section uses imports, functions, for loops and tuples from later days.)
print()
print("=" * 60)
print("10. Pro corner")
print("=" * 60)

import itertools
import timeit

# --- Euclid's GCD: a classic while loop -------------------------------------
a, b = 1071, 462
while b:                       # loop until the remainder is 0 (falsy)
    a, b = b, a % b            # tuple assignment (Day 10) updates both at once
print("GCD(1071, 462) =", a)  # 21

# --- Collatz: nobody has proved this loop always ends! ----------------------
n = 27
steps = 0
peak = n
while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    peak = max(peak, n)
    steps += 1
print(f"Collatz from 27 takes {steps} steps and peaks at {peak}")

# --- Newton's method for square roots: loop until the answer stops changing -
target = 2.0
guess = target
while abs(guess * guess - target) > 1e-12:
    guess = (guess + target / guess) / 2
print(f"Square root of 2 by Newton's method: {guess:.12f}")

# --- The walrus operator in a while condition -------------------------------
# Read data in chunks of 4 until a chunk comes back empty. The := assigns the
# chunk AND tests it, so we don't need a duplicate "read" line before the loop.
data = "while-loops-are-fun"
position = 0
while (chunk := data[position:position + 4]):    # "" (empty) is falsy -> stop
    print(f"chunk: {chunk!r}")
    position += 4

# --- itertools.count: an infinite counter for for-loops ---------------------
for i in itertools.count(1):
    if i * i > 50:
        break
print("itertools.count found:", i)

# --- while vs for performance ----------------------------------------------
def with_while():
    total = 0
    i = 0
    while i < 10_000:
        total += i
        i += 1
    return total


def with_for():
    total = 0
    for i in range(10_000):
        total += i
    return total


t_while = timeit.timeit(with_while, number=200)
t_for = timeit.timeit(with_for, number=200)
print(f"while: {t_while:.4f}s | for/range: {t_for:.4f}s | sum(range()): "
      f"{timeit.timeit(lambda: sum(range(10_000)), number=200):.4f}s")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- while repeats a block as long as its condition is True")
print("- Every loop needs a start, a check and a change")
print("- Counters count; accumulators build totals and strings")
print("- break exits the loop; continue skips to the next iteration")
print("- A loop's else runs only if the loop finished without break")
print("\nNext up: Day 08 - For Loops & Range. See you there!")
