"""
Day 27 - Iterators & Generators
===============================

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

import inspect
import itertools
import sys


# =============================================================================
# 1. ITERABLES, ITERATORS, iter() AND next()
# =============================================================================
print("=" * 60)
print("1. Iterables and iterators")
print("=" * 60)

colours = ["red", "green", "blue"]   # a list is an ITERABLE (you can loop over it)

it = iter(colours)                   # iter() gives an ITERATOR - a "bookmark"
print("type of it:", type(it).__name__)   # list_iterator
print("next(it):", next(it))         # red   - next() moves the bookmark forward
print("next(it):", next(it))         # green
print("next(it):", next(it))         # blue

# When the items run out, next() raises StopIteration.
try:
    next(it)
except StopIteration:
    print("next(it): StopIteration - nothing left!")

# next() can take a DEFAULT to return instead of raising.
print("next(it, 'done'):", next(it, "done"))

# Many things are iterable: strings, dicts, ranges, files, sets...
print("iter over a string:", next(iter("hello")))          # 'h'
print("iter over a dict:  ", next(iter({"a": 1, "b": 2})))  # 'a' (dicts iterate their keys)


# =============================================================================
# 2. WHAT A for LOOP REALLY DOES
# =============================================================================
print()
print("=" * 60)
print("2. What a for loop really does")
print("=" * 60)

# This for loop...
for colour in colours:
    print("for:  ", colour)

# ...is exactly the same as this while loop. This is the ITERATOR PROTOCOL.
iterator = iter(colours)          # step 1: get an iterator
while True:
    try:
        colour = next(iterator)   # step 2: ask for the next item
    except StopIteration:         # step 3: stop when it says "no more"
        break
    print("while:", colour)


# =============================================================================
# 3. ITERATORS ARE ONE-SHOT
# =============================================================================
print()
print("=" * 60)
print("3. Iterators are one-shot")
print("=" * 60)

numbers_iter = iter([1, 2, 3])
print("first list():  ", list(numbers_iter))    # [1, 2, 3]
print("second list(): ", list(numbers_iter))    # []  <- exhausted!

# A list can be looped many times: each for-loop calls iter() for a FRESH bookmark.
nums = [1, 2, 3]
print("list twice:    ", sum(nums), sum(nums))  # 6 6

# PRO TIP: an iterator returns ITSELF from iter() - that's how you can tell.
print("iter(it) is it?  ", iter(numbers_iter) is numbers_iter)   # True  (iterator)
print("iter(nums) is nums?", iter(nums) is nums)                 # False (iterable)


# =============================================================================
# 4. GENERATOR FUNCTIONS - yield
# =============================================================================
print()
print("=" * 60)
print("4. Generator functions with yield")
print("=" * 60)


def countdown(n):
    """Yield n, n-1, ..., 1."""
    print("  [countdown starts]")      # runs on the FIRST next(), not on the call!
    while n > 0:
        yield n                       # hand back n and PAUSE right here
        n -= 1                        # resumes from here on the next next()
    print("  [countdown finished]")   # runs when the loop ends -> StopIteration


gen = countdown(3)                     # NOTHING printed yet - the body hasn't started
print("countdown(3) returned:", type(gen).__name__)   # generator
print("next(gen):", next(gen))         # body runs until the first yield -> 3
print("next(gen):", next(gen))         # resumes after the yield -> 2
for remaining in gen:                  # a for loop finishes it off
    print("for got:", remaining)


# A generator remembers its local variables between yields - like a bookmark
# that also remembers your notes.
def running_total(values):
    total = 0
    for value in values:
        total += value
        yield total                    # total survives until the next resume


print("running totals:", list(running_total([5, 10, 20])))   # [5, 15, 35]


# =============================================================================
# 5. GENERATOR EXPRESSIONS AND LAZY EVALUATION
# =============================================================================
print()
print("=" * 60)
print("5. Generator expressions and lazy evaluation")
print("=" * 60)

squares_list = [x * x for x in range(10)]   # square brackets: a LIST, built now
squares_gen = (x * x for x in range(10))    # round brackets: a GENERATOR, built on demand
print("list:", squares_list)
print("gen: ", squares_gen)                  # <generator object ...> - no values yet!
print("first two from gen:", next(squares_gen), next(squares_gen))
print("the rest:", list(squares_gen))

# Inside a function call you can drop the extra brackets:
print("sum of squares to a million:", sum(x * x for x in range(1_000_000)))

# Laziness means short-circuiting: any() stops at the first True.
def noisy_check(n):
    print(f"  checking {n}")
    return n > 2


print("any > 2?", any(noisy_check(n) for n in [1, 2, 3, 4, 5]))   # stops at 3!

# Memory: the list stores every value, the generator stores only its state.
big_list = [x for x in range(1_000_000)]
big_gen = (x for x in range(1_000_000))
print(f"list size: {sys.getsizeof(big_list):,} bytes | generator size: {sys.getsizeof(big_gen)} bytes")
del big_list   # free the memory


# =============================================================================
# 6. INFINITE GENERATORS AND PIPELINES
# =============================================================================
print()
print("=" * 60)
print("6. Infinite generators and pipelines")
print("=" * 60)


def naturals():
    """1, 2, 3, ... forever. Only safe because generators are lazy!"""
    n = 1
    while True:
        yield n
        n += 1


print("first 5 naturals:", list(itertools.islice(naturals(), 5)))

# A PIPELINE: small generators chained together. Each line flows through every
# stage before the next line is even read - constant memory, any input size.
raw_lines = ["  apple ", "", "# comment", "banana", "   ", "cherry  "]


def stripped(lines):
    for line in lines:
        yield line.strip()


def meaningful(lines):
    for line in lines:
        if line and not line.startswith("#"):
            yield line


def numbered(lines):
    for number, line in enumerate(lines, start=1):
        yield f"{number}. {line}"


for output in numbered(meaningful(stripped(raw_lines))):
    print(" ", output)

# NOTE: a real file object is a lazy iterator of lines, so the same pipeline
#       works on `open("huge.log", encoding="utf-8")` without loading it all.


# =============================================================================
# 7. yield from
# =============================================================================
print()
print("=" * 60)
print("7. yield from")
print("=" * 60)


def first_then_second():
    yield from [1, 2]          # same as: for x in [1, 2]: yield x
    yield from "ab"


print("yield from:", list(first_then_second()))   # [1, 2, 'a', 'b']


def flatten(items):
    """Flatten nested lists of any depth."""
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)   # recursion: let the inner call do the work
        else:
            yield item


print("flatten:", list(flatten([1, [2, [3, [4]], 5], 6])))


# =============================================================================
# 8. YOUR OWN ITERATOR CLASS (a sneak peek at classes - Day 31)
# =============================================================================
print()
print("=" * 60)
print("8. Writing an iterator class")
print("=" * 60)

# (Classes come on Day 31 - skim this if it's new. It shows what a generator
#  does for you automatically.)


class Countdown:
    """An iterator written the long way: __iter__ + __next__."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self                   # an iterator returns itself

    def __next__(self):
        if self.current <= 0:
            raise StopIteration       # signal "no more items"
        value = self.current
        self.current -= 1
        return value


print("Countdown class:", list(Countdown(4)))
print("countdown gen:  ", [n for n in countdown(4)])   # same thing, far less code!


# =============================================================================
# 9. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

# PRO TIP: a generator is a suspended frame. You can watch its state change.
def two_steps():
    yield "a"
    yield "b"


g = two_steps()
print("state:", inspect.getgeneratorstate(g))   # GEN_CREATED
next(g)
print("state:", inspect.getgeneratorstate(g), "| paused at line", g.gi_frame.f_lineno)
list(g)
print("state:", inspect.getgeneratorstate(g))   # GEN_CLOSED


# PRO TIP: send() pushes a value INTO the generator; `yield` returns it.
def accumulator():
    total = 0
    while True:
        received = yield total   # give out total, then wait for a value
        total += received


acc = accumulator()
next(acc)                        # "prime" it: run to the first yield
print("send(10):", acc.send(10))  # 10
print("send(5): ", acc.send(5))   # 15


# PRO TIP: close() raises GeneratorExit at the paused yield, so finally runs.
def with_cleanup():
    try:
        yield 1
        yield 2
    finally:
        print("  cleanup ran!")


c = with_cleanup()
print("got:", next(c))
c.close()                         # prints "cleanup ran!"


# PRO TIP: a generator's return value travels inside StopIteration, and
#          `yield from` hands it back to the caller.
def worker():
    yield "working..."
    return 42


def boss():
    result = yield from worker()
    yield f"worker returned {result}"


print("yield from return value:", list(boss()))

# PRO TIP: PEP 479 - a StopIteration leaking inside a generator becomes RuntimeError.
def leaky():
    it = iter([])
    yield next(it)               # raises StopIteration INSIDE the generator


try:
    list(leaky())
except RuntimeError as error:
    print("PEP 479:", error)


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- iter() makes an iterator; next() gets items; StopIteration ends it")
print("- A for loop is just iter() + next() + catching StopIteration")
print("- Iterators are one-shot; iterables give fresh iterators")
print("- yield turns a function into a lazy, pausable generator")
print("- (x for x in ...) is a generator expression - lazy and memory-light")
print("- yield from delegates to another iterable or generator")
print("\nNext up: Day 28 - Decorators.")
