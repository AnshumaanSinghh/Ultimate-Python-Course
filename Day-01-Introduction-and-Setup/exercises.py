"""
Day 01 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and write your code under "Write your code below".
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

# -----------------------------------------------------------------------------
# SETUP FOR THE SELF-CHECK - you can ignore these lines for now.
# They quietly record everything you print, so the self-check at the bottom
# can grade your output. (It uses classes, which you'll learn on Day 31.)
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
# Print exactly this text:
#     Hello, Python!
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Several arguments
# Use ONE print() with TWO comma-separated arguments:
#     the string "Python was released in"   and   the NUMBER 1991 (no quotes!)
# so the output is exactly:
#     Python was released in 1991
# (Notice that you don't need to type the space before 1991 - print adds it.)
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Joining with sep
# Use ONE print() with the three words "red", "green", "blue" as separate
# arguments, and the sep option, to print exactly:
#     red/green/blue
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Staying on one line with end
# Use THREE separate print() calls - one for "Ready", one for "set", one for
# "go!" - and the end option, so they appear on ONE line as exactly:
#     Ready, set, go!
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Comment out a line
# The line below should NOT run. Don't delete it - turn it into a comment.
# -----------------------------------------------------------------------------
print("This line should NOT run")


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Fix the broken code
# The two lines below are broken, so they've been commented out (otherwise the
# whole file would crash). Remove the # from each line, then FIX the mistakes
# so they print:
#     Fix me
#     Me too
# Tip: un-comment one line at a time and read the error message.
# -----------------------------------------------------------------------------
# print("Fix me"
# Print("Me too")


# -----------------------------------------------------------------------------
# Exercise 7 🟡 - Draw a box
# Print this box exactly (3 lines). Count the characters carefully!
#     +----------+
#     |  Python  |
#     +----------+
# Bonus: the top and bottom lines are the same - can you avoid typing ten
# dashes? (Hint: look at how lesson.py printed its "=" divider lines.)
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Spell it out with a single print
# Print exactly:
#     P Y T H O N
# Rules: use only ONE print() call, and don't type any space characters
# inside quotes.
# Hint: the * operator can "unpack" a string into separate arguments.
# -----------------------------------------------------------------------------
# Write your code below this line 👇


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    print("Day 01 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
