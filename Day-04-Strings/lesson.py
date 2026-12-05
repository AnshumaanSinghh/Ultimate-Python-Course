"""
Day 04 - Strings
================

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
# 1. CREATING STRINGS
# =============================================================================
print("=" * 60)
print("1. Creating strings")
print("=" * 60)

single = 'Hello'                  # single quotes
double = "Hello"                  # double quotes - exactly the same thing
empty = ""                        # an EMPTY string: zero characters
print(single, double, "| empty string length:", len(empty))

# Triple quotes keep line breaks exactly as typed.
poem = """Roses are red,
Violets are blue,
Python is awesome,
And so are you."""
print(poem)


# =============================================================================
# 2. ESCAPE CHARACTERS AND RAW STRINGS
# =============================================================================
print()
print("=" * 60)
print("2. Escape characters and raw strings")
print("=" * 60)

# A backslash \ starts an "escape sequence" - a special character.
print("Name:\tAda\nAge:\t36")     # \t = tab, \n = new line
print('It\'s easy')               # \' = a single quote inside single quotes
print("She said \"hi\"")          # \" = a double quote inside double quotes
print("A real backslash: \\")     # \\ = one backslash

# GOTCHA: Windows paths contain backslashes, which can accidentally form escapes!
print("C:\new_folder")            # \n became a NEW LINE - not what we wanted
# A RAW string (r prefix) treats backslashes as plain characters.
print(r"C:\new_folder")           # C:\new_folder
# NOTE: Forward slashes also work for paths on Windows: "C:/new_folder"


# =============================================================================
# 3. INDEXING - ONE CHARACTER AT A TIME
# =============================================================================
print()
print("=" * 60)
print("3. Indexing")
print("=" * 60)

word = "Python"
#        P   y   t   h   o   n
#        0   1   2   3   4   5     <- positive indexes start at 0
#       -6  -5  -4  -3  -2  -1     <- negative indexes count from the end

print("word[0]  =", word[0])      # P  (the FIRST character is at index 0)
print("word[1]  =", word[1])      # y
print("word[5]  =", word[5])      # n
print("word[-1] =", word[-1])     # n  (the LAST character)
print("word[-2] =", word[-2])     # o
print("len(word) =", len(word))   # 6  (number of characters)

# The last valid index is always len(word) - 1.
print("Last char via len:", word[len(word) - 1])   # n
# print(word[6])                  # IndexError: string index out of range


# =============================================================================
# 4. SLICING - GRABBING A PIECE
# =============================================================================
print()
print("=" * 60)
print("4. Slicing")
print("=" * 60)

# text[start:stop] -> from start UP TO BUT NOT INCLUDING stop
print("word[0:2]  =", word[0:2])    # Py
print("word[2:5]  =", word[2:5])    # tho
print("word[2:]   =", word[2:])     # thon   - no stop: go to the end
print("word[:4]   =", word[:4])     # Pyth   - no start: begin at 0
print("word[-3:]  =", word[-3:])    # hon    - the last 3 characters
print("word[:-1]  =", word[:-1])    # Pytho  - everything except the last

# text[start:stop:step] -> step says how many to jump each time
print("word[::2]  =", word[::2])    # Pto    - every 2nd character
print("word[1::2] =", word[1::2])   # yhn    - every 2nd, starting at index 1
print("word[::-1] =", word[::-1])   # nohtyP - a negative step walks BACKWARDS

# NOTE: Slicing is forgiving - going past the end just stops at the end.
print("word[0:100] =", word[0:100])  # Python (no error!)


# =============================================================================
# 5. STRINGS ARE IMMUTABLE
# =============================================================================
print()
print("=" * 60)
print("5. Immutability")
print("=" * 60)

# You can't change a character inside an existing string:
# word[0] = "J"                   # TypeError: 'str' object does not support item assignment

# Instead, build a NEW string and (optionally) reuse the same variable name.
new_word = "J" + word[1:]
print(word, "->", new_word)       # Python -> Jython

# Methods return NEW strings. The original never changes.
shout = word.upper()
print("word:", word, "| shout:", shout)   # word is still "Python"

# GOTCHA: calling a method without storing the result does nothing useful.
name = "  ada  "
name.strip()                      # result thrown away!
print("Not stored:", "[" + name + "]")
name = name.strip()               # store it
print("Stored:    ", "[" + name + "]")


# =============================================================================
# 6. COMBINING STRINGS: +, *, len, in
# =============================================================================
print()
print("=" * 60)
print("6. Combining strings")
print("=" * 60)

first = "Ada"
last = "Lovelace"
full = first + " " + last         # + joins (concatenates) strings
print(full)                       # Ada Lovelace
print("ha" * 3)                   # hahaha  - * repeats
print("-" * 20)                   # a divider line - you've seen this trick!
print("Love" in full)             # True    - is it a substring?
print("love" in full)             # False   - case-sensitive!
print(len(full))                  # 12      - spaces count as characters


# =============================================================================
# 7. CHANGING CASE
# =============================================================================
print()
print("=" * 60)
print("7. Changing case")
print("=" * 60)

phrase = "hello WORLD from python"
print(phrase.upper())             # HELLO WORLD FROM PYTHON
print(phrase.lower())             # hello world from python
print(phrase.title())             # Hello World From Python - each word capitalised
print(phrase.capitalize())        # Hello world from python - only the first letter
print(phrase.swapcase())          # HELLO world FROM PYTHON


# =============================================================================
# 8. CLEANING WHITESPACE
# =============================================================================
print()
print("=" * 60)
print("8. Cleaning whitespace")
print("=" * 60)

messy = "   lots of space   "
print("[" + messy.strip() + "]")    # [lots of space]     both ends
print("[" + messy.lstrip() + "]")   # [lots of space   ]  left end only
print("[" + messy.rstrip() + "]")   # [   lots of space]  right end only

# strip() can also remove specific characters from the ends.
print("$$$99.95$$$".strip("$"))     # 99.95

# Method chaining: each method returns a string, so you can call the next one.
user_input = "   HeLLo WoRLD   "
print(user_input.strip().lower().capitalize())   # Hello world


# =============================================================================
# 9. SEARCHING
# =============================================================================
print()
print("=" * 60)
print("9. Searching")
print("=" * 60)

sentence = "the quick brown fox jumps over the lazy dog"
print("find('fox')    =", sentence.find("fox"))     # 16 - index where it starts
print("find('cat')    =", sentence.find("cat"))     # -1 - means "not found"
print("index('fox')   =", sentence.index("fox"))    # 16 - like find...
# sentence.index("cat")  -> ValueError (index() raises an error if missing)
print("count('the')   =", sentence.count("the"))    # 2
print("count('o')     =", sentence.count("o"))      # 4
print("startswith('the') =", sentence.startswith("the"))   # True
print("endswith('dog')   =", sentence.endswith("dog"))     # True
print("rfind('the')   =", sentence.rfind("the"))    # 31 - search from the RIGHT

# GOTCHA: find() returns -1 when missing, and -1 counts as "true" in conditions.
#         For yes/no questions, use `in` instead:  "fox" in sentence


# =============================================================================
# 10. REPLACING, SPLITTING AND JOINING
# =============================================================================
print()
print("=" * 60)
print("10. Replace, split and join")
print("=" * 60)

print("I like cats".replace("cats", "dogs"))        # I like dogs
print("a-b-c-d".replace("-", "+", 2))               # a+b+c-d (only the first 2)

# split() breaks a string into a LIST of pieces (lists are covered on Day 9).
csv_line = "Ada,36,London"
parts = csv_line.split(",")
print("split(',') ->", parts)                       # ['Ada', '36', 'London']
print("words      ->", "one  two   three".split())  # no argument = split on any spaces

# join() is the reverse: glue pieces together with a separator.
print(" | ".join(parts))                            # Ada | 36 | London
print("-".join("abc"))                              # a-b-c (a string is a sequence too!)


# =============================================================================
# 11. CHECKING CONTENT
# =============================================================================
print()
print("=" * 60)
print("11. Checking what a string contains")
print("=" * 60)

print("'2026'.isdigit()   =", "2026".isdigit())     # True  - only digits
print("'20.5'.isdigit()   =", "20.5".isdigit())     # False - "." is not a digit
print("'Python'.isalpha() =", "Python".isalpha())   # True  - only letters
print("'abc123'.isalnum() =", "abc123".isalnum())   # True  - letters or digits
print("'   '.isspace()    =", "   ".isspace())      # True  - only whitespace
print("'HELLO'.isupper()  =", "HELLO".isupper())    # True
print("'hello'.islower()  =", "hello".islower())    # True


# =============================================================================
# 12. ALIGNING AND PADDING
# =============================================================================
print()
print("=" * 60)
print("12. Aligning and padding")
print("=" * 60)

print("[" + "hi".center(10) + "]")         # [    hi    ]
print("[" + "hi".ljust(10) + "]")          # [hi        ]
print("[" + "hi".rjust(10) + "]")          # [        hi]
print("[" + "hi".center(10, "*") + "]")    # [****hi****]  - custom fill character
print("7".zfill(3))                        # 007 - pad with zeros on the left
# NOTE: Day 5 shows f-strings, an even nicer way to align text.


# =============================================================================
# 13. PRO CORNER
# =============================================================================
# (This section uses imports, functions, loops and f-strings from later days.
#  Skim it now and come back once you've met them!)
print()
print("=" * 60)
print("13. Pro corner")
print("=" * 60)

import sys
import timeit

# --- Unicode: characters are code points ------------------------------------
cafe = "café"
print("len('café') =", len(cafe))                          # 4 characters
print("UTF-8 bytes =", len(cafe.encode("utf-8")))          # 5 bytes (é needs 2)
print("ord('é') =", ord("é"), "| chr(233) =", chr(233))    # 233 and é
print("ord('A') =", ord("A"), "| ord('a') =", ord("a"))    # 65 and 97 - why "Z" < "a"

# --- casefold() for case-insensitive matching ------------------------------
street = "Straße"
print("lower():   ", street.lower())        # straße
print("casefold():", street.casefold())     # strasse
print("Match?", street.casefold() == "STRASSE".casefold())   # True

# --- Memory: 1, 2 or 4 bytes per character (PEP 393) -----------------------
print("getsizeof('a' * 100):", sys.getsizeof("a" * 100))
print("getsizeof('é' * 100):", sys.getsizeof("é" * 100))   # Latin-1 range, still 1 byte/char
print("getsizeof(U+0101 * 100):", sys.getsizeof("ā" * 100))  # needs 2 bytes per char
print("getsizeof(U+1F40D * 100):", sys.getsizeof("\U0001F40D" * 100))  # an emoji: 4 bytes per char

# --- partition and removeprefix --------------------------------------------
print("'key=value=x'.partition('=') ->", "key=value=x".partition("="))
print("removeprefix:", "www.web.com".removeprefix("www."))   # web.com
print("strip('w.') :", "www.web.com".strip("w."))            # eb.com  GOTCHA!

# --- translate: many single-character replacements in one pass -------------
table = str.maketrans("aeiou", "AEIOU")
print("translate:", "programming is fun".translate(table))   # prOgrAmmIng Is fUn

# --- join vs += performance ------------------------------------------------
def build_with_plus():
    result = ""
    for _ in range(2000):
        result += "x"
    return result


def build_with_join():
    return "".join(["x" for _ in range(2000)])


plus_time = timeit.timeit(build_with_plus, number=200)
join_time = timeit.timeit(build_with_join, number=200)
print(f"+= loop: {plus_time:.4f}s | join: {join_time:.4f}s (join is the safe, idiomatic choice)")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Strings use '...', \"...\" or triple quotes; r'...' makes raw strings")
print("- Indexes start at 0; negative indexes count from the end")
print("- Slices: text[start:stop:step] - stop is NOT included; [::-1] reverses")
print("- Strings are immutable: methods return NEW strings, so store the result")
print("- Key methods: strip, lower/upper, find, count, replace, split, join")
print("\nNext up: Day 05 - String Formatting & Input. See you there!")
