"""
Day 43 - Clean Code & PEP 8
===========================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Optional: install the tools from the README (ruff, black) and run them on
   your own old exercise files. You'll be surprised what they find!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

# PEP 8 import order: standard library, then third-party, then your own modules -
# each group separated by a blank line, alphabetical inside a group.
import ast
import contextlib
import inspect
import io
from pathlib import Path

# =============================================================================
# 1. WHY CLEAN CODE?
# =============================================================================
print("=" * 60)
print("1. Why clean code?")
print("=" * 60)

# "Code is read much more often than it is written." - Guido van Rossum
# You write a line once, but you (and your teammates) read it dozens of times
# while debugging, reviewing and extending it. Clean code saves all that time.
print("Clean code is:")
print("  - easy to READ (good names, consistent style)")
print("  - easy to CHANGE (small functions, one job each)")
print("  - hard to BREAK (clear rules, no hidden surprises)")


# =============================================================================
# 2. THE ZEN OF PYTHON
# =============================================================================
print()
print("=" * 60)
print("2. The Zen of Python")
print("=" * 60)

# "import this" prints 19 guiding principles. We capture the text so we can
# show just a few of them.
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    import this  # noqa: F401  (imported for its side effect: printing the Zen)
zen = [line for line in buffer.getvalue().splitlines() if line.strip()]
for line in zen[1:8] + [zen[-1]]:
    print("  " + line)


# =============================================================================
# 3. PEP 8: THE STYLE GUIDE
# =============================================================================
print()
print("=" * 60)
print("3. PEP 8 layout rules")
print("=" * 60)

rules = [
    ("Indentation", "4 spaces per level - never tabs"),
    ("Line length", "79 characters (many teams use 88 or 100 - be consistent)"),
    ("Blank lines", "2 around top-level functions/classes, 1 between methods"),
    ("Imports", "one per line, at the top: stdlib / third-party / local"),
    ("Spaces", "x = 1, f(a, b), items[1:3] - not x=1, f( a,b ), items[1 : 3]"),
    ("Comparisons", "if x is None / if not items - not == None / len(items) == 0"),
    ("Quotes", "pick ' or \" and stick to it (formatters choose for you)"),
]
for topic, rule in rules:
    print(f"  {topic:<12} {rule}")

# GOTCHA: "A foolish consistency is the hobgoblin of little minds" - PEP 8 itself
#         says to break a rule when following it makes code LESS readable.


# =============================================================================
# 4. NAMING
# =============================================================================
print()
print("=" * 60)
print("4. Naming conventions")
print("=" * 60)

naming = [
    ("snake_case", "variables, functions, methods, modules", "total_price, send_email()"),
    ("PascalCase", "classes, exceptions, type aliases", "ShoppingCart, PaymentError"),
    ("UPPER_CASE", "constants", "MAX_RETRIES = 3"),
    ("_leading", "'internal - please don't use from outside'", "_cache, _helper()"),
    ("__dunder__", "Python's special methods only", "__init__, __len__"),
]
for style, used_for, example in naming:
    print(f"  {style:<11} {used_for:<42} {example}")

# Good names say WHAT a thing is or does - no guessing needed.
d = 86400                       # bad: what is d? what is 86400?
SECONDS_PER_DAY = 86_400        # good: the name explains it (and _ groups digits)
print("Both hold the same value:", d == SECONDS_PER_DAY)
# GOTCHA: avoid single letters l, O and I - they look like 1 and 0 in many fonts.


# =============================================================================
# 5. DOCSTRINGS (PEP 257)
# =============================================================================
print()
print("=" * 60)
print("5. Docstrings")
print("=" * 60)


def shipping_cost(weight_kg: float, express: bool = False) -> float:
    """Return the shipping cost in dollars for a parcel.

    Args:
        weight_kg: Parcel weight in kilograms. Must be positive.
        express: Use next-day delivery (costs double).

    Returns:
        The cost, rounded to cents.

    Raises:
        ValueError: If weight_kg is not positive.
    """
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    cost = 4.99 + 1.50 * weight_kg
    return round(cost * 2 if express else cost, 2)


# The docstring is stored on the function. help() and editors display it.
print(inspect.getdoc(shipping_cost).splitlines()[0])
print("shipping_cost(2) =", shipping_cost(2), "| express:", shipping_cost(2, express=True))
# NOTE: PEP 257 basics - triple double quotes, a one-line summary ending in a
#       period, a blank line, then details. Explain WHAT and WHY, not HOW.


# =============================================================================
# 6. REFACTORING A MESSY FUNCTION, STEP BY STEP
# =============================================================================
print()
print("=" * 60)
print("6. Refactoring step by step")
print("=" * 60)

# REFACTORING = improving the structure of code WITHOUT changing what it does.
# We'll keep checking that every version gives exactly the same answers.

ORDERS = [
    {"status": "paid", "amount": 250.0},
    {"status": "pending", "amount": 80.0},
    {"status": "paid", "amount": 40.0},
    {"status": "paid", "amount": 100.0},
]


# BEFORE: it works, but what does it do? Cryptic names, magic numbers,
# deep nesting, range(len(...)), "== True" and a pointless else.
def calc(d, t):
    r = []
    for i in range(len(d)):
        if d[i]["status"] == "paid":
            if d[i]["amount"] > 100:
                x = d[i]["amount"] * 0.9
            else:
                x = d[i]["amount"]
            if t == True:  # noqa: E712  (deliberately bad style)
                x = x * 1.2
            r.append(round(x, 2))
        else:
            pass
    return r


# STEP 1 - meaningful names and direct iteration. Same logic, already readable.
def calc_step1(orders, include_tax):
    prices = []
    for order in orders:
        if order["status"] == "paid":
            if order["amount"] > 100:
                price = order["amount"] * 0.9
            else:
                price = order["amount"]
            if include_tax:
                price = price * 1.2
            prices.append(round(price, 2))
    return prices


# STEP 2 - name the magic numbers, so the business rules are visible and
#          can be changed in ONE place.
BULK_THRESHOLD = 100      # orders above this get a discount
BULK_DISCOUNT = 0.10      # 10% off
TAX_RATE = 0.20           # 20% sales tax


# STEP 3 - extract small functions that each do ONE thing, with docstrings.
def discounted(amount: float) -> float:
    """Apply the bulk discount to amounts above the threshold."""
    if amount > BULK_THRESHOLD:
        return amount * (1 - BULK_DISCOUNT)
    return amount


def with_tax(amount: float) -> float:
    """Add sales tax."""
    return amount * (1 + TAX_RATE)


# STEP 4 - the final version: a clear name, type hints, a docstring, and a
#          comprehension that reads like the specification.
def final_prices(orders: list[dict], include_tax: bool = False) -> list[float]:
    """Return the final price of every PAID order, after discounts (and tax)."""
    prices = (discounted(order["amount"]) for order in orders if order["status"] == "paid")
    return [round(with_tax(p) if include_tax else p, 2) for p in prices]


for tax in (False, True):
    results = [calc(ORDERS, tax), calc_step1(ORDERS, tax), final_prices(ORDERS, tax)]
    same = all(result == results[0] for result in results)
    print(f"include_tax={tax!s:<5} -> {results[-1]}   all versions agree: {same}")
# NOTE: in real projects, write TESTS first (Day 41) - they prove the refactor
#       didn't change behaviour, so you can clean up fearlessly.


# =============================================================================
# 7. PYTHONIC IDIOMS: BEFORE AND AFTER
# =============================================================================
print()
print("=" * 60)
print("7. Pythonic idioms")
print("=" * 60)

names = ["Ana", "Ben", "Cy"]
scores = [91, 78, 85]

# Looping with an index: enumerate() instead of range(len(...))
for i in range(len(names)):          # before
    pass
for position, name in enumerate(names, start=1):   # after
    pass
print("Last pair from enumerate:", position, name)

# Looping over two lists together: zip()
best = max(zip(scores, names))       # pairs (91, 'Ana'), (78, 'Ben'), ...
print("Best score:", best)

# Checking emptiness: rely on truthiness
if len(names) != 0:                  # before
    pass
if names:                            # after
    print("names is not empty")

# Several comparisons: membership test with "in"
day = "sat"
is_weekend = day == "sat" or day == "sun"   # before
is_weekend = day in {"sat", "sun"}          # after
print("Weekend?", is_weekend)

# Building a list: a comprehension instead of append in a loop
passed = []
for score in scores:                 # before
    if score >= 80:
        passed.append(score)
passed = [score for score in scores if score >= 80]    # after
print("Passed:", passed)

# Default values from a dict: .get() instead of if/else
stock = {"apples": 3}
pears = stock["pears"] if "pears" in stock else 0      # before
pears = stock.get("pears", 0)                          # after
print("Pears in stock:", pears)

# Any / all instead of flag variables
print("Anyone above 90?", any(score > 90 for score in scores))
print("Everyone above 70?", all(score > 70 for score in scores))


# =============================================================================
# 8. CLEAN FUNCTIONS
# =============================================================================
print()
print("=" * 60)
print("8. Clean functions")
print("=" * 60)
guidelines = [
    "Do ONE thing - if you need 'and' to describe it, split it",
    "Keep it short - fits on one screen, ideally under ~20 lines",
    "Few parameters - 3+ is a hint to group them (a dataclass, Day 37)",
    "Avoid flag arguments - save(user, True) hides meaning; use keywords or 2 functions",
    "Return early (guard clauses) instead of nesting if inside if inside if",
    "No surprises - don't modify arguments or globals unexpectedly",
]
for rule in guidelines:
    print("  -", rule)


# =============================================================================
# 9. PRO CORNER: WHAT LINTERS DO (A MINI LINTER)
# =============================================================================
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

# Tools like ruff and flake8 read your source code and report problems.
# Here's a tiny one that checks THIS file for a few PEP 8 rules.
source = Path(__file__).read_text(encoding="utf-8")
problems = []
for number, line in enumerate(source.splitlines(), start=1):
    if len(line) > 100:
        problems.append((number, "E501 line longer than 100 characters"))
    if line != line.rstrip():
        problems.append((number, "W291 trailing whitespace"))
    if line.startswith("\t"):
        problems.append((number, "W191 indentation uses a tab"))
print(f"Mini linter on lesson.py: {len(problems)} problem(s) found")


# PRO TIP: cyclomatic complexity counts the independent paths through a
#          function (1 + each if/for/while/except/and/or). Above ~10, a function
#          is hard to test. The ast module lets us measure it:
def complexity(func) -> int:
    tree = ast.parse(inspect.getsource(func))
    branches = (ast.If, ast.IfExp, ast.For, ast.While, ast.ExceptHandler)
    score = 1
    for node in ast.walk(tree):
        if isinstance(node, branches):
            score += 1
        elif isinstance(node, ast.BoolOp):
            score += len(node.values) - 1
        elif isinstance(node, ast.comprehension):
            score += len(node.ifs)
    return score


for func in (calc, final_prices, discounted):
    print(f"  complexity of {func.__name__:<13} = {complexity(func)}")

# PRO TIP: the real tools (see the README for setup):
#   ruff check .      lints (replaces flake8, isort, pyupgrade...) - very fast
#   ruff format .     formats code (black-compatible)
#   black .           the "uncompromising" formatter - ends style debates
#   mypy .            type checking (Day 39)
#   pre-commit        runs all of the above automatically before every commit


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Code is read far more than it's written - optimise for the reader")
print("- PEP 8: 4 spaces, snake_case functions, PascalCase classes, UPPER constants")
print("- PEP 257 docstrings explain what a function does, its args and returns")
print("- Refactor in small steps, checking behaviour stays the same")
print("- Let tools (ruff, black, mypy) enforce style so reviews focus on logic")
print("\nNext up: Day 44 - Concurrency: Threads & Processes!")
