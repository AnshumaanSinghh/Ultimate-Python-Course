"""
Day 25 - Regular Expressions
============================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change patterns, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

TIP: paste any pattern from this file into https://regex101.com (choose the
"Python" flavour) to see a step-by-step explanation of what it matches.
"""

import re     # Python's built-in regular expression module
import sys
import time


# =============================================================================
# 1. WHY REGEX? AND WHY RAW STRINGS?
# =============================================================================
print("=" * 60)
print("1. Why regex? And why raw strings?")
print("=" * 60)

text = "Call 555-1234 or 555-9876 before 5pm."

# A regex describes the SHAPE of text: \d means "a digit", {3} means "three times".
# findall() returns every piece of the text that matches the pattern.
print(re.findall(r"\d{3}-\d{4}", text))     # ['555-1234', '555-9876']

# NOTE: the r before the quotes makes a RAW string: backslashes stay as typed.
print(len("\b"), "<- '\\b' in a normal string is ONE backspace character")
print(len(r"\b"), "<- r'\\b' is TWO characters: a backslash and b (what regex wants)")
# GOTCHA: without r, the pattern "\bcat\b" contains backspaces and never matches.
print("Without r:", re.findall("\bcat\b", "cat scatter cat"))     # []
print("With r:   ", re.findall(r"\bcat\b", "cat scatter cat"))    # ['cat', 'cat']


# =============================================================================
# 2. search, match AND fullmatch
# =============================================================================
print()
print("=" * 60)
print("2. search, match and fullmatch")
print("=" * 60)

order = "Order 66 shipped on day 3"

m = re.search(r"\d+", order)     # search: the FIRST match ANYWHERE in the text
print("search:   ", m)           # <re.Match object; span=(6, 8), match='66'>
if m:                            # NOTE: always check - no match returns None
    print("  group():", m.group())            # '66'  - the matched text
    print("  span(): ", m.span())             # (6, 8) - where it starts and ends

print("match:    ", re.match(r"\d+", order))  # None - match only looks at the START
print("match:    ", re.match(r"Order", order))  # matches - "Order" is at the start

# fullmatch: the WHOLE string must match. Perfect for validating input.
for pin in ["1234", "12345", "12a4", "1234 "]:
    ok = re.fullmatch(r"\d{4}", pin) is not None
    print(f"  fullmatch(r'\\d{{4}}', {pin!r:8}) -> {ok}")

# GOTCHA: re.match(r"\d{4}", "12345") SUCCEEDS (it matches "1234" at the start).
print("match on '12345':", re.match(r"\d{4}", "12345") is not None, "<- why match is bad for validation")


# =============================================================================
# 3. BUILDING BLOCKS - CHARACTER CLASSES AND ANCHORS
# =============================================================================
print()
print("=" * 60)
print("3. Building blocks")
print("=" * 60)

sample = "Ana_99 paid $42.50 on 2026-12-02!"
print(r"\d   digits:          ", re.findall(r"\d", sample)[:6], "...")
print(r"\w+  word chunks:     ", re.findall(r"\w+", sample))     # letters, digits, _
print(r"\s   whitespace count:", len(re.findall(r"\s", sample)))
print(r"[aeiou] vowels:       ", re.findall(r"[aeiou]", sample))
print(r"[^a-zA-Z0-9 ] symbols:", re.findall(r"[^a-zA-Z0-9 ]", sample))
print(r"\$\d+\.\d{2} money:    ", re.findall(r"\$\d+\.\d{2}", sample))   # $ and . escaped!

# Anchors match POSITIONS, not characters.
print(r"^\w+ first word:      ", re.findall(r"^\w+", sample))    # ['Ana_99']
print(r"\w+!$ last word:      ", re.findall(r"\w+!$", sample))   # ['02!']
# \b = word boundary: "cat" as a whole word, not inside "concatenate".
print(r"\bcat\b whole words:  ", re.findall(r"\bcat\b", "cat concatenate cat."))

# | means OR.
print(r"cat|dog:              ", re.findall(r"cat|dog", "hotdog catalog"))


# =============================================================================
# 4. QUANTIFIERS - HOW MANY?
# =============================================================================
print()
print("=" * 60)
print("4. Quantifiers")
print("=" * 60)

print(r"colou?r  (? = optional): ", re.findall(r"colou?r", "color colour colouur"))
print(r"go+gle   (+ = 1 or more):", re.findall(r"go+gle", "ggle gogle google gooogle"))
print(r"ab*c     (* = 0 or more):", re.findall(r"ab*c", "ac abc abbbc"))
print(r"\d{2,4}  (2 to 4 times): ", re.findall(r"\d{2,4}", "1 12 123 12345"))

# Greedy vs lazy: greedy takes as MUCH as possible, lazy (+?) as LITTLE.
html = "<b>bold</b> and <i>italic</i>"
print("greedy <.+> :", re.findall(r"<.+>", html))     # one huge match
print("lazy   <.+?>:", re.findall(r"<.+?>", html))    # each tag separately
# PRO TIP: a negated class is often clearer AND faster than lazy matching:
print("class <[^>]+>:", re.findall(r"<[^>]+>", html))


# =============================================================================
# 5. GROUPS - CAPTURING PARTS OF A MATCH
# =============================================================================
print()
print("=" * 60)
print("5. Groups")
print("=" * 60)

m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Due: 2026-12-02")
print("group(0) whole:", m.group(0))       # '2026-12-02'
print("group(1) year: ", m.group(1))       # '2026'
print("groups():      ", m.groups())       # ('2026', '12', '02')

# Named groups: (?P<name>...) - much easier to read later.
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", "Due: 2026-12-02")
print("m['month']:    ", m["month"])       # '12'
print("groupdict():   ", m.groupdict())    # {'year': '2026', 'month': '12', 'day': '02'}

# (?:...) groups WITHOUT capturing - handy for repeating several characters.
print("(?:ha)+ :", re.findall(r"(?:ha)+", "haha hahaha ha!"))   # ['haha', 'hahaha', 'ha']

# Backreference: \1 means "the same text group 1 matched" -> repeated words.
print("doubled words:", re.findall(r"\b(\w+) \1\b", "this is is a test test"))


# =============================================================================
# 6. findall AND finditer
# =============================================================================
print()
print("=" * 60)
print("6. findall and finditer")
print("=" * 60)

tweet = "Learning #python and #regex today! #100DaysOfCode"
# With ONE group, findall returns just the group's text.
print("hashtags:", re.findall(r"#(\w+)", tweet))
# With SEVERAL groups, findall returns tuples.
print("pairs:   ", re.findall(r"(\w+)=(\d+)", "x=1, y=22, z=333"))

# finditer gives match objects one at a time - you get positions too,
# and it doesn't build a whole list in memory (great for huge texts).
for m in re.finditer(r"#(\w+)", tweet):
    print(f"  found {m.group(1)!r} at position {m.start()}")


# =============================================================================
# 7. sub AND split - CHANGING AND CUTTING TEXT
# =============================================================================
print()
print("=" * 60)
print("7. sub and split")
print("=" * 60)

print(re.sub(r"\s+", " ", "too    many \t\n spaces"))            # collapse whitespace
print(re.sub(r"\d", "#", "Card 1234-5678"))                       # Card ####-####
# \1, \2 in the replacement insert the captured groups - here we reorder a date.
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", "2026-12-02"))   # 02/12/2026
print(re.sub(r"(?P<y>\d{4})", r"[\g<y>]", "Year 2026"))           # named group in replacement


# A FUNCTION as the replacement: it receives each match and returns new text.
def double_price(match):
    value = float(match.group(1))       # the captured number, as a float
    return f"${value * 2:.2f}"          # the text that replaces the whole match


print(re.sub(r"\$(\d+(?:\.\d+)?)", double_price, "Tea $2.50, cake $4"))   # Tea $5.00, cake $8.00

# split on a pattern instead of a single character.
print(re.split(r"[,;]\s*", "apples, pears;plums,  figs"))   # ['apples', 'pears', 'plums', 'figs']


# =============================================================================
# 8. FLAGS
# =============================================================================
print()
print("=" * 60)
print("8. Flags")
print("=" * 60)

print("IGNORECASE:", re.findall(r"python", "Python PYTHON python", flags=re.IGNORECASE))
lines = "first line\nsecond line\nthird line"
print("no MULTILINE:", re.findall(r"^\w+", lines))                   # only the very start
print("MULTILINE:   ", re.findall(r"^\w+", lines, flags=re.MULTILINE))  # start of EVERY line
print("DOTALL:      ", re.findall(r"first.*line", lines, flags=re.DOTALL)[0].count("\n"), "newlines matched by .")

# VERBOSE: whitespace in the pattern is ignored and # starts a comment.
PHONE_RE = re.compile(
    r"""
    \(?(\d{3})\)?    # area code, brackets optional
    [\s.-]?          # optional separator: space, dot or dash
    (\d{3})          # first three digits
    [\s.-]?          # optional separator
    (\d{4})          # last four digits
    """,
    re.VERBOSE,
)
for phone in ["(555) 123-4567", "555.123.4567", "5551234567", "55-1234"]:
    m = PHONE_RE.fullmatch(phone)
    print(f"  {phone:<15} -> {'-'.join(m.groups()) if m else 'invalid'}")


# =============================================================================
# 9. VALIDATING AND EXTRACTING - REAL EXAMPLES
# =============================================================================
print()
print("=" * 60)
print("9. Real-world examples")
print("=" * 60)

# A PRACTICAL email check (not perfect - no regex is - but good enough for forms).
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")
for email in ["ana@example.com", "ana.silva+news@mail.co.uk", "ana@", "@example.com"]:
    print(f"  {email:<26} valid? {EMAIL_RE.fullmatch(email) is not None}")

# Extracting structured data from a log line with named groups.
LOG_RE = re.compile(r"(?P<time>\d{2}:\d{2}:\d{2}) \[(?P<level>[A-Z]+)\] (?P<msg>.*)")
log = """09:15:02 [INFO] Server started
09:15:07 [ERROR] Database timeout
09:16:00 [INFO] Retrying"""
for m in LOG_RE.finditer(log):
    if m["level"] == "ERROR":
        print("  Error at", m["time"], "->", m["msg"])


# =============================================================================
# 10. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("10. Pro corner")
print("=" * 60)

# PRO TIP: re.escape makes user text safe to put inside a pattern.
user_input = "1+1=2?"
print("escaped:", re.escape(user_input))   # 1\+1=2\?
print("found:  ", re.findall(re.escape(user_input), "Is 1+1=2? Yes."))

# PRO TIP: lookarounds check what's around a position without consuming it.
print("thousands:", re.sub(r"(?<=\d)(?=(?:\d{3})+$)", ",", "1234567"))      # 1,234,567
print("price not in EUR:", re.findall(r"\d+(?! EUR)\b", "10 USD 20 EUR 30 GBP"))

# PRO TIP: \d matches ANY Unicode digit, not just 0-9. re.ASCII restricts it.
arabic_three = "٣"   # ARABIC-INDIC DIGIT THREE
print("\\d matches Arabic digit?      ", bool(re.fullmatch(r"\d", arabic_three)))            # True
print("\\d with re.ASCII matches it?  ", bool(re.fullmatch(r"\d", arabic_three, re.ASCII)))  # False

# PRO TIP: catastrophic backtracking. (a+)+$ has nested quantifiers, so on text
#          that ALMOST matches, the engine tries exponentially many splits.
#          Each extra 2 characters roughly QUADRUPLES the time.
print("Catastrophic backtracking with r'(a+)+$':")
for n in (14, 16, 18, 20):
    start = time.perf_counter()
    re.match(r"(a+)+$", "a" * n + "!")
    print(f"  {n} chars -> {time.perf_counter() - start:.4f}s")
start = time.perf_counter()
re.match(r"a+$", "a" * 20 + "!")              # same meaning, no nesting
print(f"  r'a+$' on 20 chars -> {time.perf_counter() - start:.6f}s (instant)")

# PRO TIP: Python 3.11+ supports possessive quantifiers / atomic groups, which
#          refuse to backtrack. (Guarded so this file still runs on 3.10.)
if sys.version_info >= (3, 11):
    start = time.perf_counter()
    re.match(r"(?>a+)+$", "a" * 20 + "!")
    print(f"  atomic (?>a+)+$ on 20 chars -> {time.perf_counter() - start:.6f}s")

# PRO TIP: compile once and reuse - clearer names, and no cache lookups.
WORD_RE = re.compile(r"\w+")
print("Pattern object:", WORD_RE, "-> flags:", WORD_RE.flags)


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Write patterns as raw strings: r'\\d+'")
print("- search = anywhere, match = start, fullmatch = whole string")
print("- Classes (\\d \\w \\s [...]), anchors (^ $ \\b), quantifiers (* + ? {m,n})")
print("- Groups capture parts; named groups (?P<name>...) are clearer")
print("- findall/finditer extract, sub replaces, split cuts")
print("- Beware greedy .* and nested quantifiers")
print("\nNext up: Day 26 - Collections & Itertools.")
