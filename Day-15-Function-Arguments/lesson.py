"""
Day 15 - Function Arguments
===========================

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
# 1. POSITIONAL VS KEYWORD ARGUMENTS
# =============================================================================
print("=" * 60)
print("1. Positional vs keyword arguments")
print("=" * 60)


def describe_pet(animal, name):
    """Return a short description of a pet."""
    return f"{name} the {animal}"


# POSITIONAL: values are matched to parameters by their ORDER.
print(describe_pet("cat", "Tom"))               # Tom the cat
print(describe_pet("Tom", "cat"))               # GOTCHA: cat the Tom - order matters!

# KEYWORD: values are matched by NAME, so the order doesn't matter.
print(describe_pet(name="Tom", animal="cat"))   # Tom the cat

# MIXED: positional arguments must come FIRST.
print(describe_pet("dog", name="Rex"))          # Rex the dog
# describe_pet(animal="dog", "Rex")             # SyntaxError: positional argument follows keyword argument
# describe_pet("dog", animal="cat")             # TypeError: got multiple values for argument 'animal'

# NOTE: keyword arguments make calls easier to read:
#   send_email("ana@x.com", "Hi", True)                    <- what is True?
#   send_email("ana@x.com", "Hi", high_priority=True)      <- obvious!


# =============================================================================
# 2. DEFAULT VALUES
# =============================================================================
print()
print("=" * 60)
print("2. Default values")
print("=" * 60)


def greet(name, greeting="Hello"):              # greeting is OPTIONAL
    return f"{greeting}, {name}!"


print(greet("Ana"))                             # Hello, Ana!  (default used)
print(greet("Ana", "Hi"))                       # Hi, Ana!     (positional override)
print(greet("Ana", greeting="Hey"))             # Hey, Ana!    (keyword override)


def make_coffee(size="medium", milk=True, sugar=0):
    """Every parameter has a default, so all of them are optional."""
    milk_text = "with milk" if milk else "black"
    return f"A {size} coffee, {milk_text}, {sugar} sugar(s)"


print(make_coffee())                            # all defaults
print(make_coffee("large"))                     # override the first one
print(make_coffee(sugar=2))                     # skip to the one you want by NAME
print(make_coffee(milk=False, size="small"))

# GOTCHA: parameters WITH defaults must come AFTER parameters without them.
#   def broken(a=1, b):   -> SyntaxError: non-default argument follows default argument


# =============================================================================
# 3. *args - ANY NUMBER OF POSITIONAL ARGUMENTS
# =============================================================================
print()
print("=" * 60)
print("3. *args")
print("=" * 60)


def total(*numbers):                            # the * collects extras into a TUPLE
    print("  numbers received:", numbers)
    return sum(numbers)


print(total(1, 2, 3))                           # (1, 2, 3) -> 6
print(total(10))                                # (10,) -> 10
print(total())                                  # () -> 0


# *args can follow normal parameters:
def make_sentence(subject, *words):
    return subject + " " + " ".join(words) + "."


print(make_sentence("Python", "is", "really", "fun"))   # Python is really fun.

# NOTE: "args" is only a convention - the * does the work. Use a descriptive
#       name when you can: *numbers, *words, *paths.

# GOTCHA: passing a LIST gives you ONE argument (a list inside the tuple).
def show_args(*args):
    return args


print(show_args(1, 2, 3))                       # (1, 2, 3)   - three arguments
print(show_args([1, 2, 3]))                     # ([1, 2, 3],) - ONE argument: a list!
# So total([1, 2, 3]) would crash: sum() can't add a list to 0.
# Section 5 shows the fix: total(*[1, 2, 3]).


# =============================================================================
# 4. **kwargs - ANY NUMBER OF KEYWORD ARGUMENTS
# =============================================================================
print()
print("=" * 60)
print("4. **kwargs")
print("=" * 60)


def build_profile(name, **details):             # ** collects extras into a DICT
    print("  details received:", details)
    profile = {"name": name}
    profile.update(details)                     # merge the extras in (Day 11)
    return profile


print(build_profile("Ana", age=28, city="Lisbon"))
print(build_profile("Ben"))                     # details is just {}


def print_report(title, *items, **options):     # all three kinds together
    separator = options.get("separator", ", ")
    upper = options.get("upper", False)
    text = separator.join(items)
    if upper:
        text = text.upper()
    print(f"  {title}: {text}")


print_report("Fruit", "apple", "kiwi", "mango")
print_report("Fruit", "apple", "kiwi", separator=" | ", upper=True)


# =============================================================================
# 5. UNPACKING INTO A CALL WITH * AND **
# =============================================================================
print()
print("=" * 60)
print("5. Unpacking into a call")
print("=" * 60)


def volume(length, width, height):
    return length * width * height


dims = [2, 3, 4]
print(volume(*dims))                            # same as volume(2, 3, 4) -> 24

options = {"width": 3, "height": 4}
print(volume(2, **options))                     # same as volume(2, width=3, height=4) -> 24

# Unpacking also fixes the GOTCHA from section 3:
numbers = [1, 2, 3]
print(total(*numbers))                          # each item becomes its own argument -> 6

# You've seen * with print since Day 1:
print(*["a", "b", "c"], sep="-")                # a-b-c

# GOTCHA: ** needs STRING keys that match parameter names.
# volume(**{"depth": 1, "width": 2, "height": 3})   # TypeError: unexpected keyword argument 'depth'


# =============================================================================
# 6. KEYWORD-ONLY (*) AND POSITIONAL-ONLY (/) PARAMETERS
# =============================================================================
print()
print("=" * 60)
print("6. Keyword-only and positional-only parameters")
print("=" * 60)


# Everything AFTER a bare * must be passed BY NAME.
def format_price(amount, *, currency="USD", decimals=2):
    return f"{amount:.{decimals}f} {currency}"


print(format_price(9.5))                        # 9.50 USD
print(format_price(9.5, currency="EUR"))        # 9.50 EUR
print(format_price(1234, decimals=0, currency="JPY"))   # 1234 JPY
# format_price(9.5, "EUR")                      # TypeError: takes 1 positional argument but 2 were given
# NOTE: this forces readable calls - nobody can write format_price(9.5, "EUR", 0)


# Everything BEFORE a / must be passed BY POSITION (Python 3.8+).
def square(number, /):
    return number * number


print(square(4))                                # 16
# square(number=4)                              # TypeError: positional-only argument passed as keyword
# NOTE: many built-ins are positional-only. Try len(obj=[1, 2]) - it fails!


# The full order, all in one function:
def everything(pos_only, /, normal, *args, kw_only, **kwargs):
    print(f"  pos_only={pos_only}, normal={normal}, args={args}, "
          f"kw_only={kw_only}, kwargs={kwargs}")


everything(1, 2, 3, 4, kw_only=5, extra=6)
everything(1, normal=2, kw_only=5)


# =============================================================================
# 7. THE MUTABLE DEFAULT TRAP
# =============================================================================
print()
print("=" * 60)
print("7. The mutable default trap")
print("=" * 60)


def add_item_buggy(item, cart=[]):              # BAD: the [] is created ONCE
    cart.append(item)
    return cart


print(add_item_buggy("apple"))                  # ['apple']
print(add_item_buggy("bread"))                  # ['apple', 'bread']  <- surprise!
print(add_item_buggy("milk"))                   # ['apple', 'bread', 'milk']
# WHY: default values are evaluated ONE time, when the def line runs.
#      Every call that uses the default gets the SAME list object.


def add_item(item, cart=None):                  # GOOD: None as a "not given" marker
    if cart is None:                            # use `is` to compare with None
        cart = []                               # a FRESH list on every call
    cart.append(item)
    return cart


print(add_item("apple"))                        # ['apple']
print(add_item("bread"))                        # ['bread']  <- independent!
my_cart = ["cheese"]
print(add_item("wine", my_cart))                # ['cheese', 'wine'] - a cart you pass in still works

# NOTE: immutable defaults (numbers, strings, None, tuples) are always safe,
#       because they can't be changed in place.


# =============================================================================
# 8. PRO CORNER
# =============================================================================
# (Beginners: skim this section - it shows how Python stores arguments.)
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

import inspect

# PRO TIP: defaults are stored ON the function object - you can see the trap!
print("buggy defaults:", add_item_buggy.__defaults__)    # (['apple', 'bread', 'milk'],)
print("keyword-only defaults:", format_price.__kwdefaults__)

# PRO TIP: inspect.signature describes every parameter and its kind.
sig = inspect.signature(everything)
print("signature:", sig)
for param in sig.parameters.values():
    print(f"  {param.name:<9} {param.kind.name}")

# PRO TIP: sig.bind() checks whether a call WOULD be valid, without calling.
try:                                            # try/except: Day 22
    inspect.signature(format_price).bind(9.5, "EUR")
except TypeError as error:
    print("bind() rejected the call:", error)

# PRO TIP: a private sentinel detects "argument not given" even when None
#          is a perfectly valid value for the caller to pass.
_MISSING = object()


def lookup(data, key, default=_MISSING):
    if key in data:
        return data[key]
    if default is _MISSING:
        return f"<no default for {key!r}>"      # a real API would raise KeyError
    return default


print(lookup({"a": 1}, "b"))                    # <no default for 'b'>
print(lookup({"a": 1}, "b", None))              # None - the caller's choice is respected


# PRO TIP: *args, **kwargs forward EVERYTHING - the heart of decorators (Day 28).
def logged(func):
    def wrapper(*args, **kwargs):               # accept any arguments...
        print(f"  -> {func.__name__}{args} {kwargs}")
        return func(*args, **kwargs)            # ...and pass them on untouched
    return wrapper


logged_volume = logged(volume)
print("result:", logged_volume(2, width=3, height=4))


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Positional args match by order; keyword args match by name")
print("- def f(x, y=10): y is optional; required parameters come first")
print("- *args collects a tuple, **kwargs collects a dict")
print("- f(*list) and f(**dict) unpack values into a call")
print("- After * = keyword-only; before / = positional-only")
print("- Never use a mutable default: use None and create it inside")
print("\nNext up: Day 16 - Scope & Closures. See you there!")
