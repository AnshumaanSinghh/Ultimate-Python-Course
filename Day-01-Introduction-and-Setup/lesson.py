"""
Day 01 - Introduction & Setup
=============================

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

NOTE: This text in triple quotes at the very top of the file is called a
"docstring". It describes what the file is about. Python stores it, but it
doesn't print it or run it.
"""

# =============================================================================
# 1. YOUR FIRST LINE OF PYTHON
# =============================================================================
# NOTE: Any line starting with # is a COMMENT. Python skips it completely.
#       Comments are notes for humans reading the code.

print("=" * 60)          # "=" * 60 repeats the "=" character 60 times (a divider line)
print("1. Your first line of Python")
print("=" * 60)

# print() displays whatever you put between its parentheses.
# Text must be wrapped in quotes. Text in quotes is called a STRING.
print("Hello, World!")

# NOTE: Python runs your file from the TOP to the BOTTOM, one line at a time.
#       That's why the divider above printed before "Hello, World!".


# =============================================================================
# 2. PRINTING DIFFERENT KINDS OF VALUES
# =============================================================================
print()                  # print() with nothing inside prints an empty line
print("=" * 60)
print("2. Printing different kinds of values")
print("=" * 60)

print("I am a string")   # text -> needs quotes
print(42)                # a whole number (an "integer") -> no quotes
print(3.14)              # a decimal number (a "float") -> no quotes
print(10 + 5)            # Python calculates first, then prints the result: 15
print("10 + 5")          # GOTCHA: in quotes it's just TEXT, so it prints: 10 + 5

# Single quotes and double quotes both create strings. They behave the same.
print('single quotes work')
print("double quotes work too")

# Use double quotes when your text contains an apostrophe...
print("It's a great day to learn Python")
# ...or single quotes when your text contains double quotes.
print('She said "Python is fun!"')

# PRO TIP: PEP 8 (Python's style guide) doesn't force one quote style - just be
#          consistent. Most modern formatters (like "black") prefer double quotes.


# =============================================================================
# 3. PRINTING SEVERAL VALUES AT ONCE
# =============================================================================
print()
print("=" * 60)
print("3. Printing several values at once")
print("=" * 60)

# Separate values with commas. print() puts a SPACE between them automatically.
print("I am", 25, "years old")        # I am 25 years old
print("Python", "is", "awesome")      # Python is awesome

# You can mix text and calculations in one print().
print("2 + 2 =", 2 + 2)               # 2 + 2 = 4
print("Minutes in a day:", 24 * 60)   # Minutes in a day: 1440


# =============================================================================
# 4. CONTROLLING OUTPUT WITH sep AND end
# =============================================================================
print()
print("=" * 60)
print("4. Controlling output with sep and end")
print("=" * 60)

# sep = what goes BETWEEN the values (default is a single space " ").
print("2026", "12", "02", sep="-")            # 2026-12-02
print("apples", "bananas", "cherries", sep=", ")   # apples, bananas, cherries
print("no", "spaces", "here", sep="")         # nospaceshere

# end = what goes AFTER the last value (default is "\n", a new line).
# Changing end lets the NEXT print() continue on the same line.
print("Loading", end="")
print(".", end="")
print(".", end="")
print(".", end="")
print(" done!")                               # Loading... done!

# You can use sep and end together.
print("a", "b", "c", sep="|", end="  <- custom sep and end\n")   # a|b|c  <- custom sep and end

# NOTE: "\n" is a special "escape sequence" meaning NEW LINE.
#       You'll learn more escape sequences on Day 4.
print("Line one\nLine two\nLine three")


# =============================================================================
# 5. COMMENTS - NOTES FOR HUMANS
# =============================================================================
print()
print("=" * 60)
print("5. Comments")
print("=" * 60)

# This line is a comment, so nothing happens.
print("Comments are ignored by Python")   # a comment can also go AFTER code

# "Commenting out" means putting # before code to switch it off temporarily:
# print("You will NOT see this line, because it is commented out")

print("The line above this one in the file was skipped")

# Good comments explain WHY, not WHAT. Compare:
#   Bad:  multiply by 60
#   Good: convert hours to minutes for the timer display
# PRO TIP: In most editors, Ctrl + / (Cmd + / on Mac) toggles comments on the
#          selected lines - a huge time saver.


# =============================================================================
# 6. ERRORS ARE YOUR FRIENDS
# =============================================================================
print()
print("=" * 60)
print("6. Errors are your friends")
print("=" * 60)

# These lines are commented out because each one would STOP the program.
# Try un-commenting ONE at a time, run the file, and read the error message.
# Then put the # back.
#
# print("Hello"            # SyntaxError: '(' was never closed
# Print("Hello")           # NameError: name 'Print' is not defined (capital P!)
# print("Age: " + 5)       # TypeError: can only concatenate str (not "int") to str
#    print("indented")     # IndentationError: unexpected indent

print("How to read an error message:")
print("  1. Start at the LAST line - it names the error and explains it.")
print("  2. Look just above it for the file name and line number.")
print("  3. Check that line AND the line before it (missing brackets often")
print("     cause an error to be reported one line late).")


# =============================================================================
# 7. PRO CORNER - HOW PYTHON RUNS YOUR CODE
# =============================================================================
# (Beginners: feel free to skim this section. It uses tools you'll learn later.)
print()
print("=" * 60)
print("7. Pro corner")
print("=" * 60)

import sys   # "import" loads extra tools from Python's standard library (Day 19)

# sys.version tells you exactly which Python is running this file.
print("Running Python", sys.version.split()[0])
# sys.executable is the full path of the Python program itself - handy when you
# have several Pythons installed and aren't sure which one is being used.
print("Interpreter path:", sys.executable)

# PRO TIP: CPython compiles your code to BYTECODE before running it.
#          The "dis" (disassembler) module shows those low-level instructions.
import dis

print('\nBytecode for: print("Hi")')
dis.dis('print("Hi")')
# NOTE: The exact instructions differ between Python versions - that's normal.
#       Bytecode is an internal detail, not part of the language.

# PRO TIP: print() can write somewhere other than the screen's normal output.
#          sys.stderr is the "error" stream. Tools like loggers use it so that
#          error messages don't get mixed into data you redirect to a file.
print("This goes to standard error", file=sys.stderr)

# PRO TIP: The * operator "unpacks" a collection into separate arguments.
#          Each letter of the string becomes its own argument to print().
print(*"PYTHON", sep=" ")     # P Y T H O N

# PRO TIP: "import this" prints the Zen of Python - 19 guiding principles of the
#          language. Uncomment the next line to read them.
# import this


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- print() shows text, numbers and the results of calculations")
print("- Several values go in one print(), separated by commas")
print("- sep sets what goes BETWEEN values, end sets what goes AFTER them")
print("- # starts a comment, which Python ignores")
print("- Error messages are read from the bottom up")
print("\nNext up: Day 02 - Variables & Data Types. See you there!")
