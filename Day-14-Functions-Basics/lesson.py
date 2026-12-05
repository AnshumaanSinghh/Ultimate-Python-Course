"""
Day 14 - Functions Basics
=========================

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
# 1. WHY FUNCTIONS?
# =============================================================================
print("=" * 60)
print("1. Why functions?")
print("=" * 60)

# Without functions we repeat ourselves. Imagine printing a banner 3 times:
#   print("*" * 30); print("  Welcome!"); print("*" * 30)   ... copy, paste, paste
# If you later want 40 stars, you must fix EVERY copy. A function fixes that:
# write the code ONCE, give it a name, use the name everywhere.
# This principle is called DRY - "Don't Repeat Yourself".

# You've used functions since Day 1 - print(), len(), sorted() are all functions.
print(len("hello"))             # calling a built-in function: 5


# =============================================================================
# 2. DEFINING AND CALLING A FUNCTION
# =============================================================================
print()
print("=" * 60)
print("2. Defining and calling a function")
print("=" * 60)


def print_banner():             # def + name + () + colon
    print("*" * 30)             # the indented lines are the function's BODY
    print("  Welcome to Day 14!")
    print("*" * 30)


# NOTE: the def above only CREATED the function - nothing was printed yet.
#       The body runs each time we CALL the function with ():
print_banner()
print_banner()

# GOTCHA: without parentheses you just refer to the function - it doesn't run.
print(print_banner)             # <function print_banner at 0x...>


# =============================================================================
# 3. PARAMETERS AND ARGUMENTS
# =============================================================================
print()
print("=" * 60)
print("3. Parameters and arguments")
print("=" * 60)


def greet(name):                # `name` is a PARAMETER - a placeholder variable
    print(f"Hello, {name}!")


greet("Ana")                    # "Ana" is the ARGUMENT - the real value passed in
greet("Ben")                    # same code, different data


def describe_pet(animal, pet_name):     # two parameters
    print(f"I have a {animal} called {pet_name}.")


describe_pet("cat", "Tom")      # arguments fill parameters IN ORDER ("positional")
describe_pet("Tom", "cat")      # GOTCHA: order matters! "I have a Tom called cat."

# You can also name the arguments ("keyword arguments") - then order doesn't matter.
describe_pet(pet_name="Rex", animal="dog")   # more on this tomorrow (Day 15)

# GOTCHA: the wrong number of arguments is an error.
# greet()                       # TypeError: greet() missing 1 required positional argument
# greet("Ana", "Ben")           # TypeError: greet() takes 1 positional argument but 2 were given


# =============================================================================
# 4. return - SENDING A VALUE BACK
# =============================================================================
print()
print("=" * 60)
print("4. return")
print("=" * 60)


def add(a, b):
    return a + b                # hand the result BACK to whoever called us


total = add(2, 3)               # the call add(2, 3) is REPLACED by its result: 5
print("total =", total)
print(add(10, add(1, 1)))       # results can be used inside other calls: 12
print(add("Py", "thon"))        # works for anything that supports +: Python


# print vs return - the most important idea today!
def add_and_print(a, b):
    print("inside:", a + b)     # SHOWS the value on screen...
    # ...but there's no return, so the function gives back None


result = add_and_print(2, 3)
print("result =", result)       # None - the caller got nothing useful
# NOTE: print is for HUMANS (shows output). return is for CODE (passes data on).

# return ENDS the function immediately - great for "early exits".
def safe_divide(a, b):
    if b == 0:
        return None             # stop right here - the line below never runs
    return a / b


print(safe_divide(10, 4))       # 2.5
print(safe_divide(10, 0))       # None


# Returning SEVERAL values: Python packs them into a tuple (Day 10).
def min_and_max(numbers):
    return min(numbers), max(numbers)


low, high = min_and_max([4, 1, 9, 7])      # unpack the tuple
print("low:", low, "high:", high)         # low: 1 high: 9
print(min_and_max([4, 1, 9, 7]))          # (1, 9) - it really is a tuple


# A function can have several return statements - only ONE of them runs.
def sign(number):
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    return "zero"


for n in [5, -3, 0]:
    print(n, "is", sign(n))


# =============================================================================
# 5. DOCSTRINGS
# =============================================================================
print()
print("=" * 60)
print("5. Docstrings")
print("=" * 60)


def bmi(weight_kg, height_m):
    """Return the body-mass index for a weight in kg and a height in metres.

    BMI = weight / height squared.

    >>> round(bmi(70, 1.75), 1)
    22.9
    """
    return weight_kg / height_m ** 2


# The docstring is stored on the function. Editors show it when you hover.
print(bmi.__doc__)
print(f"BMI for 70kg, 1.75m: {bmi(70, 1.75):.1f}")
# NOTE: help(bmi) prints a nicely formatted version - try it in the REPL!


# =============================================================================
# 6. FUNCTIONS AS BUILDING BLOCKS
# =============================================================================
print()
print("=" * 60)
print("6. Functions as building blocks")
print("=" * 60)


# Each function does ONE small job...
def subtotal(prices):
    """Return the sum of all prices."""
    return sum(prices)


def apply_discount(amount, percent):
    """Return amount reduced by `percent` per cent."""
    return amount * (1 - percent / 100)


def add_tax(amount, rate):
    """Return amount with tax added (rate 0.2 means 20%)."""
    return amount * (1 + rate)


# ...and bigger functions combine the small ones.
def checkout(prices, discount_percent, tax_rate):
    """Return the final price, rounded to 2 decimal places."""
    amount = subtotal(prices)
    amount = apply_discount(amount, discount_percent)
    amount = add_tax(amount, tax_rate)
    return round(amount, 2)


cart = [10, 20, 30]
print("Subtotal:", subtotal(cart))                    # 60
print("Final price:", checkout(cart, 10, 0.2))        # 64.8
# NOTE: reading checkout() is like reading a recipe. Each step has a clear
#       name, and each small function can be tested on its own.


# Functions work brilliantly with the loops and collections you already know.
def average(numbers):
    """Return the average of a list of numbers, or 0 for an empty list."""
    if not numbers:             # an empty list is "falsy" (Day 6)
        return 0
    return sum(numbers) / len(numbers)


class_scores = {"math": [80, 92, 75], "art": [95, 88], "music": []}
for subject, marks in class_scores.items():
    print(f"{subject:<6} average: {average(marks):.1f}")


# =============================================================================
# 7. LOCAL VARIABLES
# =============================================================================
print()
print("=" * 60)
print("7. Local variables")
print("=" * 60)


def make_greeting(name):
    message = f"Hi {name}, nice to see you!"    # `message` is LOCAL
    return message


print(make_greeting("Cara"))
# print(message)                # NameError - `message` only exists INSIDE the function

# Parameters are local too. Changing them doesn't affect the caller's variable:
def double_it(x):
    x = x * 2                   # rebinds the LOCAL name x only
    return x


value = 10
print(double_it(value), value)  # 20 10 - the caller's `value` is unchanged
# NOTE: Day 16 explores scope (local vs global) in detail.


# =============================================================================
# 8. PRO CORNER
# =============================================================================
# (Beginners: skim this section - it shows what functions really are.)
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

import dis

# PRO TIP: functions are OBJECTS. You can give them another name...
speak = greet                   # no () - we're not calling it
speak("Dev")                    # Hello, Dev!


# ...store them in data structures...
def shout(text):
    return text.upper() + "!"


def whisper(text):
    return text.lower() + "..."


styles = {"loud": shout, "soft": whisper}
for style_name, style_func in styles.items():
    print(style_name, "->", style_func("Hello"))


# ...and pass them to other functions ("higher-order functions").
def apply_twice(func, value):
    return func(func(value))


print(apply_twice(shout, "hey"))                     # HEY!!
print(sorted(["banana", "Apple", "cherry"], key=str.lower))

# PRO TIP: function objects carry useful metadata.
print("name:     ", bmi.__name__)
print("locals:   ", bmi.__code__.co_varnames)        # ('weight_kg', 'height_m')
print("arg count:", bmi.__code__.co_argcount)        # 2


# PRO TIP: every function ends with an invisible `return None`.
def does_nothing():
    pass


print("does_nothing() returns:", does_nothing())     # None
print("\nBytecode of does_nothing (note the None being returned):")
dis.dis(does_nothing)


# PRO TIP: `...` (Ellipsis) is a popular placeholder body for stubs.
def todo_later():
    ...


# PRO TIP: `def` runs at RUNTIME - you can create functions conditionally.
USE_METRIC = True
if USE_METRIC:
    def distance_label(value):
        return f"{value} km"
else:
    def distance_label(value):
        return f"{value} miles"
print(distance_label(42))


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- def name(parameters): creates a function; name(arguments) calls it")
print("- return hands a value back; print only shows it on screen")
print("- No return statement means the function returns None")
print("- return a, b gives back a tuple you can unpack")
print("- Docstrings document functions; small functions combine into programs")
print("\nNext up: Day 15 - Function Arguments. See you there!")
