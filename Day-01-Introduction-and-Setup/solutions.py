"""
Day 01 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

# -----------------------------------------------------------------------------
# SETUP FOR THE SELF-CHECK - records everything printed so it can be graded.
# (Same as in exercises.py - you can ignore it.)
# -----------------------------------------------------------------------------
import sys


class _Recorder:
    def __init__(self, stream):
        self.stream = stream
        self.parts = []

    def write(self, text):
        self.parts.append(text)
        return self.stream.write(text)

    def flush(self):
        self.stream.flush()


_recorder = _Recorder(sys.stdout)
sys.stdout = _recorder
# ------------------------------- END OF SETUP --------------------------------


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Hello, Python!
# -----------------------------------------------------------------------------
# The text goes inside quotes so Python treats it as a string, and inside
# print( ) so it's displayed. Punctuation inside the quotes is printed as-is.
print("Hello, Python!")


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Several arguments
# -----------------------------------------------------------------------------
# Two arguments separated by a comma. print() puts a space between them
# automatically (the default sep=" "), so we DON'T add a space at the end of
# the string ourselves.
print("Python was released in", 1991)

# GOTCHA: print("Python was released in " + 1991) would CRASH with a TypeError,
#         because + can't join a string and a number. Commas avoid that problem.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Joining with sep
# -----------------------------------------------------------------------------
# sep replaces the default space between the arguments with "/".
print("red", "green", "blue", sep="/")

# PRO VERSION: if the words were already in a list, you'd use str.join (Day 4):
#     print("/".join(["red", "green", "blue"]))


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Staying on one line with end
# -----------------------------------------------------------------------------
# end replaces the default new line ("\n") that print() adds at the end.
# The first two calls end with ", " so the next print continues the same line.
# The last call keeps the default end, which finishes the line.
print("Ready", end=", ")
print("set", end=", ")
print("go!")


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Comment out a line
# -----------------------------------------------------------------------------
# A # at the start turns the whole line into a comment, so Python skips it.
# print("This line should NOT run")


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Fix the broken code
# -----------------------------------------------------------------------------
# Bug 1: the closing parenthesis was missing -> SyntaxError: '(' was never closed
print("Fix me")
# Bug 2: Python is case-sensitive. "Print" isn't defined, "print" is.
#        -> NameError: name 'Print' is not defined
print("Me too")


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Draw a box
# -----------------------------------------------------------------------------
# Straightforward version: type each line exactly.
#     print("+----------+")
#     print("|  Python  |")
#     print("+----------+")
#
# Bonus version: "-" * 10 repeats the dash ten times, so we can't miscount.
# The + operator then glues the strings together: "+" + "----------" + "+".
print("+" + "-" * 10 + "+")
print("|  Python  |")
print("+" + "-" * 10 + "+")

# PRO VERSION: one print() with sep="\n" puts each argument on its own line:
#     border = "+" + "-" * 10 + "+"
#     print(border, "|  Python  |", border, sep="\n")
# (You'll meet variables like `border` tomorrow, on Day 2.)


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Spell it out with a single print
# -----------------------------------------------------------------------------
# *"PYTHON" unpacks the string into six separate arguments:
#     print("P", "Y", "T", "H", "O", "N")
# and print() separates arguments with a space by default.
print(*"PYTHON")

# PRO TIP: unpacking with * works on ANY iterable - strings, lists, ranges...
#     print(*range(1, 6), sep=", ")   ->   1, 2, 3, 4, 5
# We'll explore iterables and unpacking in depth on Days 10 and 27.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
sys.stdout = _recorder.stream  # stop recording
_output_lines = "".join(_recorder.parts).splitlines()


def _printed(text):
    """True if `text` was printed as a whole line."""
    return text in _output_lines


def _check(label, test):
    """Run one test function and print PASS/FAIL without crashing."""
    try:
        test()
    except AssertionError as error:
        print(f"  [FAIL] {label} -> {error}")
        return False
    except Exception as error:  # a bug in the exercise code
        print(f"  [FAIL] {label} -> {type(error).__name__}: {error}")
        return False
    print(f"  [PASS] {label}")
    return True


def _test_ex1():
    assert _printed("Hello, Python!"), "print exactly: Hello, Python!"


def _test_ex2():
    assert _printed("Python was released in 1991"), "print exactly: Python was released in 1991"


def _test_ex3():
    assert _printed("red/green/blue"), "print exactly: red/green/blue (use sep='/')"


def _test_ex4():
    assert _printed("Ready, set, go!"), "print exactly: Ready, set, go! (use end=', ')"


def _test_ex5():
    assert not _printed("This line should NOT run"), "comment out the line with a # at the start"


def _test_ex6():
    assert _printed("Fix me"), "un-comment and fix the first line so it prints: Fix me"
    assert _printed("Me too"), "un-comment and fix the second line so it prints: Me too"


def _test_ex7():
    box = ["+----------+", "|  Python  |", "+----------+"]
    for start in range(len(_output_lines) - 2):
        if _output_lines[start:start + 3] == box:
            return
    assert False, "print the 3 lines of the box exactly, one after another"


def _test_ex8():
    assert _printed("P Y T H O N"), "print exactly: P Y T H O N"


if __name__ == "__main__":
    print()
    print("Day 01 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Hello, Python!", _test_ex1),
        _check("Exercise 2 - Several arguments", _test_ex2),
        _check("Exercise 3 - Joining with sep", _test_ex3),
        _check("Exercise 4 - Staying on one line with end", _test_ex4),
        _check("Exercise 5 - Comment out a line", _test_ex5),
        _check("Exercise 6 - Fix the broken code", _test_ex6),
        _check("Exercise 7 - Draw a box", _test_ex7),
        _check("Exercise 8 - Spell it out", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
