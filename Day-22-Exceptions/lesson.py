"""
Day 22 - Exceptions
===================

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

import sys

# =============================================================================
# 1. WHAT IS AN EXCEPTION?
# =============================================================================
print("=" * 60)
print("1. What is an exception?")
print("=" * 60)

# When Python hits a problem it can't handle, it RAISES an EXCEPTION: an
# object describing what went wrong. If nobody handles it, the program stops
# and prints a traceback. You've already met many of them:
#
#   int("abc")          -> ValueError        (right type, bad value)
#   "age" + 5           -> TypeError         (wrong type)
#   [1, 2][10]          -> IndexError        (no such position)
#   {"a": 1}["b"]       -> KeyError          (no such key)
#   10 / 0              -> ZeroDivisionError
#   open("missing.txt") -> FileNotFoundError
#   undefined_name      -> NameError

# Let's trigger each one safely and look at the exception's TYPE and MESSAGE.
experiments = [
    lambda: int("abc"),
    lambda: "age" + 5,
    lambda: [1, 2][10],
    lambda: {"a": 1}["b"],
    lambda: 10 / 0,
]
for experiment in experiments:
    try:
        experiment()
    except Exception as error:      # catch ANY ordinary exception (demo only!)
        print(f"{type(error).__name__:<18} -> {error}")


# =============================================================================
# 2. try / except - HANDLING AN EXCEPTION
# =============================================================================
print()
print("=" * 60)
print("2. try / except")
print("=" * 60)

# Put the risky code in `try`. If it raises, Python jumps to the matching
# `except` block instead of crashing.
user_input = "42x"
try:
    age = int(user_input)
    print("You are", age)
except ValueError:
    print(f"{user_input!r} is not a whole number - please try again.")

print("...and the program keeps running!")


# Several except blocks: Python checks them top to bottom and runs the FIRST
# one that matches.
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("  cannot divide by zero")
    except TypeError as error:          # `as error` gives you the exception object
        print("  wrong types:", error)
    return None


print("10 / 4   =", safe_divide(10, 4))
print("10 / 0   ->", safe_divide(10, 0))
print("10 / 'x' ->", safe_divide(10, "x"))

# One except block can catch several types with a TUPLE:
for raw in ["7", "seven", None]:
    try:
        print("int:", int(raw))
    except (ValueError, TypeError) as error:
        print(f"could not convert {raw!r}: {type(error).__name__}")

# GOTCHA: a bare `except:` (or `except BaseException:`) also catches Ctrl+C
#         (KeyboardInterrupt) and sys.exit() (SystemExit), so your program
#         can't even be stopped. Always name the exceptions you expect.


# =============================================================================
# 3. else AND finally
# =============================================================================
print()
print("=" * 60)
print("3. else and finally")
print("=" * 60)


def parse_score(text):
    print(f"parse_score({text!r}):")
    try:
        score = int(text)
    except ValueError:
        print("   except  -> runs only if the try block raised")
        return None
    else:
        print("   else    -> runs only if the try block did NOT raise")
        return score
    finally:
        print("   finally -> ALWAYS runs, even after return")


print("   result:", parse_score("90"))
print("   result:", parse_score("ninety"))

# NOTE: Keep the `try` block SMALL - only the line that can fail. Put the code
#       that should run on success in `else`, so you don't accidentally catch
#       errors from it. Use `finally` for clean-up (closing things, releasing
#       locks) - though `with` (Days 21 and 29) is usually even better.


# =============================================================================
# 4. RAISING EXCEPTIONS
# =============================================================================
print()
print("=" * 60)
print("4. Raising exceptions")
print("=" * 60)


def set_age(age):
    # Your own functions should raise exceptions when given bad input,
    # instead of printing a message or returning a strange value.
    if not isinstance(age, int):
        raise TypeError(f"age must be an int, not {type(age).__name__}")
    if age < 0 or age > 150:
        raise ValueError(f"age must be between 0 and 150, got {age}")
    return age


for value in [30, -5, "thirty"]:
    try:
        print("set_age ->", set_age(value))
    except (TypeError, ValueError) as error:
        print(f"set_age({value!r}) raised {type(error).__name__}: {error}")


# A bare `raise` inside an except block RE-RAISES the same exception - handy
# when you want to log something but still let the error continue upwards.
def load_setting(settings, key):
    try:
        return settings[key]
    except KeyError:
        print(f"  (log) missing setting {key!r} - passing the error on")
        raise


try:
    load_setting({"theme": "dark"}, "language")
except KeyError as error:
    print("caller handled KeyError:", error)


# =============================================================================
# 5. THE EXCEPTION HIERARCHY
# =============================================================================
print()
print("=" * 60)
print("5. The exception hierarchy")
print("=" * 60)

# Exceptions are organised in a family tree. Catching a parent also catches
# all of its children:
#
#   BaseException
#    +-- SystemExit, KeyboardInterrupt      <- don't catch these normally
#    +-- Exception                          <- base of all "ordinary" errors
#         +-- ArithmeticError
#         |    +-- ZeroDivisionError
#         +-- LookupError
#         |    +-- IndexError
#         |    +-- KeyError
#         +-- OSError
#         |    +-- FileNotFoundError, PermissionError, ...
#         +-- ValueError, TypeError, ...

print("KeyError is a LookupError?   ", issubclass(KeyError, LookupError))      # True
print("IndexError is a LookupError? ", issubclass(IndexError, LookupError))    # True
print("FileNotFoundError is OSError?", issubclass(FileNotFoundError, OSError)) # True
print("KeyboardInterrupt is Exception?", issubclass(KeyboardInterrupt, Exception))  # False

# One handler for both "no such key" and "no such index":
data = {"scores": [10, 20]}
for path in (("scores", 5), ("names", 0)):
    try:
        print(data[path[0]][path[1]])
    except LookupError as error:
        print(f"lookup {path} failed with {type(error).__name__}")

# GOTCHA: order matters - put SPECIFIC exceptions before general ones.
#         `except Exception:` first would swallow everything below it.

# The method resolution order (MRO) shows an exception's whole family line:
print("ZeroDivisionError ancestry:", [cls.__name__ for cls in ZeroDivisionError.__mro__])


# =============================================================================
# 6. CUSTOM EXCEPTIONS
# =============================================================================
print()
print("=" * 60)
print("6. Custom exceptions")
print("=" * 60)

# Define your own exception types with `class`. (Classes are taught properly
# on Day 31 - for now, read `class X(Exception): pass` as "X is a new kind
# of Exception".) A small HIERARCHY lets callers catch errors precisely.


class BankError(Exception):
    """Base class for every error raised by our banking code."""


class AccountNotFoundError(BankError):
    """The requested account doesn't exist."""


class InsufficientFundsError(BankError):
    """A withdrawal is larger than the balance."""

    def __init__(self, balance, amount):
        # Store useful details as attributes so callers can react to them.
        self.balance = balance
        self.amount = amount
        super().__init__(f"tried to withdraw {amount}, but the balance is only {balance}")


accounts = {"ACC-1": 100}


def withdraw(account_id, amount):
    if account_id not in accounts:
        raise AccountNotFoundError(f"no account {account_id!r}")
    if amount > accounts[account_id]:
        raise InsufficientFundsError(accounts[account_id], amount)
    accounts[account_id] -= amount
    return accounts[account_id]


for account_id, amount in [("ACC-1", 30), ("ACC-1", 500), ("ACC-9", 10)]:
    try:
        print(f"withdraw({account_id!r}, {amount}) -> new balance", withdraw(account_id, amount))
    except InsufficientFundsError as error:
        print(f"declined: {error} (short by {error.amount - error.balance})")
    except BankError as error:          # catches any OTHER bank problem
        print(f"bank error ({type(error).__name__}): {error}")


# =============================================================================
# 7. EXCEPTION CHAINING: raise ... from ...
# =============================================================================
print()
print("=" * 60)
print("7. Exception chaining")
print("=" * 60)


class ConfigError(Exception):
    """The configuration is invalid."""


def read_port(config):
    try:
        return int(config["port"])
    except KeyError as error:
        # `from error` records the ORIGINAL cause. The traceback will show
        # both: "The above exception was the direct cause of...".
        raise ConfigError("the config has no 'port' setting") from error
    except ValueError as error:
        raise ConfigError(f"port must be a number, got {config['port']!r}") from error


for config in [{"port": "8080"}, {"host": "x"}, {"port": "eighty"}]:
    try:
        print("port:", read_port(config))
    except ConfigError as error:
        cause = error.__cause__        # the exception we chained from
        print(f"ConfigError: {error}  <- caused by {type(cause).__name__}: {cause}")

# `raise NewError(...) from None` hides the original cause when it would only
# confuse the user (for example, an internal KeyError behind a clean API).

# NOTE: if you raise a new exception inside an except block WITHOUT `from`,
#       Python still remembers the first one in __context__ and prints
#       "During handling of the above exception, another exception occurred".


# =============================================================================
# 8. EAFP VS LBYL
# =============================================================================
print()
print("=" * 60)
print("8. EAFP vs LBYL")
print("=" * 60)

stock = {"apples": 5, "pears": 0}

# LBYL = "Look Before You Leap": check first, then act.
item = "bananas"
if item in stock:
    print("LBYL:", stock[item])
else:
    print(f"LBYL: no {item} in stock")

# EAFP = "Easier to Ask Forgiveness than Permission": just try it, and
# handle the exception if it fails. This is the more "Pythonic" style.
try:
    print("EAFP:", stock[item])
except KeyError:
    print(f"EAFP: no {item} in stock")

# Why EAFP is often better:
#  - no race condition: a file can be deleted between "if path.exists()" and
#    "open(path)", but try/except FileNotFoundError can't be fooled
#  - the common (successful) case runs without an extra check
#  - it works for anything that behaves correctly ("duck typing")
# LBYL is fine when the check is cheap and failure is COMMON, e.g. user input.
# And for dicts, the best answer is often neither: stock.get(item, 0)
print("dict.get:", stock.get(item, 0))


# =============================================================================
# 9. PRO CORNER - tracebacks, cost, notes and exception groups
# =============================================================================
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

import traceback
from contextlib import suppress
from pathlib import Path
from timeit import timeit

# PRO TIP: the traceback module formats exceptions without crashing - useful
#          for logging. format_exception_only gives the last line.
try:
    {"a": 1}["missing"]
except KeyError as error:
    print("formatted:", traceback.format_exception_only(type(error), error)[-1].strip())
    # Every exception carries its traceback: which file and line raised it.
    tb = error.__traceback__
    print("raised on line", tb.tb_lineno, "of", Path(tb.tb_frame.f_code.co_filename).name)

# PRO TIP: contextlib.suppress is a tidy way to ignore one expected error.
with suppress(FileNotFoundError):
    open("this_file_does_not_exist.txt", encoding="utf-8")
print("suppress(): the missing file was ignored")

# PRO TIP: since Python 3.11, entering a try block is "zero-cost" - there's
#          no setup work when nothing is raised. RAISING is what's expensive.
no_try = timeit("x = 1 + 1", number=200_000)
with_try = timeit("try:\n    x = 1 + 1\nexcept ValueError:\n    pass", number=200_000)
raising = timeit("try:\n    raise ValueError\nexcept ValueError:\n    pass", number=200_000)
print(f"no try {no_try:.4f}s | try, no raise {with_try:.4f}s | raise+catch {raising:.4f}s")
print("(Raising is much slower - use exceptions for EXCEPTIONAL cases.)")

# PRO TIP: Python 3.11 added add_note() to attach extra context to an
#          exception without replacing it. We check the version first so this
#          file still runs on Python 3.10.
if sys.version_info >= (3, 11):
    try:
        try:
            int("12a")
        except ValueError as error:
            error.add_note("while reading line 7 of scores.txt")
            raise
    except ValueError as error:
        print("add_note ->", error, "| notes:", error.__notes__)
else:
    print("add_note() needs Python 3.11+ (you have", sys.version.split()[0] + ")")

# PRO TIP: 3.11 also added ExceptionGroup, used to report SEVERAL errors at
#          once (e.g. from concurrent tasks). The `except*` syntax that
#          handles them can't appear in a file meant to run on 3.10 (it's a
#          SyntaxError there), so here we use the group's split() method.
if sys.version_info >= (3, 11):
    group = ExceptionGroup("validation failed", [ValueError("bad email"), TypeError("age must be int"), ValueError("bad phone")])  # noqa: F821
    value_errors, others = group.split(ValueError)
    print("ExceptionGroup ->", len(group.exceptions), "errors;",
          "ValueErrors:", [str(e) for e in value_errors.exceptions],
          "| others:", [str(e) for e in others.exceptions])
else:
    print("ExceptionGroup needs Python 3.11+")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- try/except handles errors; catch SPECIFIC exception types")
print("- else runs when nothing failed; finally ALWAYS runs")
print("- raise ValueError('message') signals bad input in your functions")
print("- Exceptions form a hierarchy - catching a parent catches its children")
print("- Custom exceptions: a small hierarchy under one base class")
print("- raise NewError(...) from error keeps the original cause")
print("- EAFP (try it) is usually more Pythonic than LBYL (check first)")
print("\nNext up: Day 23 - CSV & JSON. See you there!")
