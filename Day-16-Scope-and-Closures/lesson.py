"""
Day 16 - Scope & Closures
=========================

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
# 1. WHAT IS SCOPE?
# =============================================================================
print("=" * 60)
print("1. What is scope?")
print("=" * 60)


def make_tea():
    # 'water' is created INSIDE the function, so it is LOCAL to make_tea.
    # It only exists while make_tea is running.
    water = "hot"
    print("Tea with", water, "water")


make_tea()

# Outside the function, 'water' doesn't exist. Trying to use it raises a
# NameError. We catch the error here so the lesson keeps running.
# (try/except is covered properly on Day 22.)
try:
    print(water)  # noqa: F821  (tells linters this error is on purpose)
except NameError as error:
    print("Outside the function ->", error)

# NOTE: Every CALL gets a brand-new set of local variables. Calling make_tea()
#       twice creates 'water' twice, and throws it away twice.


# =============================================================================
# 2. THE LEGB RULE
# =============================================================================
print()
print("=" * 60)
print("2. The LEGB rule: Local -> Enclosing -> Global -> Built-in")
print("=" * 60)

level = "global"            # G: assigned at the top level of this file


def outer():
    level = "enclosing"     # E: a local of outer, "enclosing" for inner

    def inner():
        level = "local"     # L: a local of inner
        print("inner sees:", level)   # Python finds the LOCAL one first

    inner()
    print("outer sees:", level)       # outer's own local


outer()
print("module sees:", level)          # the global one

# B = Built-in: names like print, len and range live in the built-in scope.
# Python only looks there if the name isn't found in L, E or G.
print("len is a built-in:", len("scope"))   # 5


def only_reads_global():
    # No assignment to 'level' in this function, so Python searches outward:
    # not local -> no enclosing function -> found in GLOBAL.
    print("only_reads_global sees:", level)


only_reads_global()

# GOTCHA: Because built-ins are searched LAST, a global with the same name
#         "shadows" (hides) the built-in. Never name variables list, str, sum,
#         max, input, etc. We demonstrate it inside a function so the damage
#         stays local:


def shadowing_demo():
    sum = 100               # this local 'sum' hides the built-in sum()
    try:
        sum([1, 2, 3])      # 100([1, 2, 3]) -> TypeError
    except TypeError as error:
        print("Shadowed built-in ->", error)


shadowing_demo()
print("Outside, the real sum() still works:", sum([1, 2, 3]))   # 6


# =============================================================================
# 3. READING VS ASSIGNING GLOBALS - THE global KEYWORD
# =============================================================================
print()
print("=" * 60)
print("3. Reading vs assigning globals")
print("=" * 60)

score = 0


def broken_add_point():
    # GOTCHA: 'score += 1' ASSIGNS to score, so Python treats score as LOCAL
    #         for the whole function. Reading it before it has a value fails.
    score += 1  # noqa: F823


try:
    broken_add_point()
except UnboundLocalError as error:
    print("UnboundLocalError ->", error)


def add_point():
    global score            # "score" now refers to the module-level variable
    score += 1


add_point()
add_point()
print("score after two add_point() calls:", score)   # 2


# The BETTER way: pass values in, return results out. No hidden side effects.
def add_points(current, points):
    return current + points


score = add_points(score, 10)
print("score after add_points:", score)              # 12

# PRO TIP: Functions that only depend on their arguments ("pure functions") are
#          easy to test, reuse and reason about. Reach for 'global' only for
#          true module-wide settings, and even then think twice.


# =============================================================================
# 4. NESTED FUNCTIONS AND nonlocal
# =============================================================================
print()
print("=" * 60)
print("4. Nested functions and nonlocal")
print("=" * 60)


def countdown(start):
    current = start

    def tick():
        nonlocal current    # 'current' belongs to the ENCLOSING function
        current -= 1
        return current

    # Three calls to tick() all change the SAME 'current' variable.
    print("ticks:", tick(), tick(), tick())
    print("current is now", current)


countdown(5)                # ticks: 4 3 2 / current is now 2

# NOTE: Without 'nonlocal', 'current -= 1' would make 'current' local to tick
#       and raise UnboundLocalError, exactly like the global example above.


# =============================================================================
# 5. FUNCTIONS ARE FIRST-CLASS OBJECTS
# =============================================================================
print()
print("=" * 60)
print("5. Functions are first-class objects")
print("=" * 60)


def shout(text):
    return text.upper() + "!"


def whisper(text):
    return text.lower() + "..."


# Store a function in a variable. NO parentheses: we want the function itself.
yell = shout
print(yell("hello"))                       # HELLO!
print("Same object?", yell is shout)       # True


# Pass a function as an argument to another function.
def apply(func, value):
    return func(value)


print(apply(shout, "python"))              # PYTHON!
print(apply(whisper, "PYTHON"))            # python...
print(apply(len, "python"))                # 6 (built-ins are functions too)

# Put functions in a data structure, e.g. a dict of "commands".
styles = {"loud": shout, "quiet": whisper}
for name, style in styles.items():
    print(f"{name:>5} -> {style('Closures')}")

# Functions even have attributes.
print("shout.__name__ =", shout.__name__)  # shout


# =============================================================================
# 6. CLOSURES - FUNCTIONS THAT REMEMBER
# =============================================================================
print()
print("=" * 60)
print("6. Closures")
print("=" * 60)


def make_multiplier(factor):
    # 'factor' is a local of make_multiplier...
    def multiply(number):
        # ...but multiply USES it, so Python keeps it alive for multiply.
        return number * factor

    return multiply         # return the function, don't call it


double = make_multiplier(2)
triple = make_multiplier(3)
print("double(10) =", double(10))   # 20
print("triple(10) =", triple(10))   # 30
# make_multiplier finished long ago, yet each closure remembers its own factor.


# A closure with private, changeable state:
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter


clicks = make_counter()
views = make_counter()      # a separate counter with its OWN count
print("clicks:", clicks(), clicks(), clicks())   # 1 2 3
print("views: ", views())                        # 1 (independent)


# A practical example: a configurable formatter.
def make_price_formatter(currency_symbol, decimals=2):
    def format_price(amount):
        return f"{currency_symbol}{amount:,.{decimals}f}"

    return format_price


usd = make_price_formatter("$")
inr = make_price_formatter("Rs.", decimals=0)
print(usd(1234.75))         # $1,234.75
print(inr(1234.75))         # Rs.1,235 (rounded to 0 decimal places)


# =============================================================================
# 7. PRO CORNER - CELLS, BYTECODE AND THE LATE-BINDING TRAP
# =============================================================================
print()
print("=" * 60)
print("7. Pro corner")
print("=" * 60)

# PRO TIP: The compiler records which names are local, captured, or free.
print("make_counter locals captured by inner functions:",
      make_counter.__code__.co_cellvars)        # ('count',)
print("clicks free variables:", clicks.__code__.co_freevars)   # ('count',)

# The captured value lives in a "cell" object shared by both functions.
print("clicks.__closure__[0].cell_contents =", clicks.__closure__[0].cell_contents)  # 3

# A plain function that captures nothing has no closure at all.
print("shout.__closure__ =", shout.__closure__)   # None

# PRO TIP: Cell variables use LOAD_DEREF/STORE_DEREF instead of LOAD_FAST.
import dis

print("\nBytecode of the counter() closure (note the *_DEREF instructions):")
dis.dis(clicks)

# GOTCHA - LATE BINDING: closures capture VARIABLES, not VALUES.
late = [lambda: i for i in range(3)]
print("\nLate binding:  ", [f() for f in late])     # [2, 2, 2]

# Fix 1: a default argument is evaluated once, when the lambda is DEFINED.
early = [lambda i=i: i for i in range(3)]
print("Default-arg fix:", [f() for f in early])    # [0, 1, 2]

# Fix 2: functools.partial freezes arguments immediately (Day 17).
from functools import partial


def identity(x):
    return x


frozen = [partial(identity, i) for i in range(3)]
print("partial fix:    ", [f() for f in frozen])   # [0, 1, 2]

# PRO TIP: globals() is the module's namespace dict. Handy for introspection,
#          but treat it as read-only in real code.
print("\n'score' in globals():", "score" in globals(), "->", globals()["score"])


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Variables created in a function are LOCAL and vanish when it returns")
print("- Python resolves names with LEGB: Local, Enclosing, Global, Built-in")
print("- Assigning makes a name local; 'global'/'nonlocal' change that")
print("- Functions are objects: store them, pass them, return them")
print("- A closure is an inner function that remembers its enclosing variables")
print("- Closures capture variables (late binding) - use i=i or partial to fix")
print("\nNext up: Day 17 - Lambda & Functional Tools. See you there!")
