"""
Day 27 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import itertools


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Take the first N with next()
# -----------------------------------------------------------------------------
def first_n(iterable, n):
    """Return a list of the first n items of any iterable."""
    iterator = iter(iterable)          # get a bookmark into the iterable
    result = []
    for _ in range(n):                 # at most n steps - safe even if infinite
        try:
            result.append(next(iterator))
        except StopIteration:          # ran out early: return what we have
            break
    return result

# PRO VERSION: islice does exactly this, lazily, in C:
#     return list(itertools.islice(iterable, n))
# ALSO NICE: a sentinel default avoids try/except:
#     _missing = object()
#     item = next(iterator, _missing)
#     if item is _missing: break


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Countdown generator
# -----------------------------------------------------------------------------
def countdown(n):
    """Yield n, n-1, ..., 1."""
    while n > 0:
        yield n        # pause here, handing n to the caller
        n -= 1         # resume here next time

# PRO VERSION: yield from range(n, 0, -1)


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Squares generator expression
# -----------------------------------------------------------------------------
def squares(n):
    """Return a generator expression of squares 0..(n-1)."""
    # Round brackets make a generator expression: no values are computed until
    # someone iterates it. Square brackets would build a whole list right away.
    return (i * i for i in range(n))


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Infinite Fibonacci
# -----------------------------------------------------------------------------
def fibonacci():
    """Yield Fibonacci numbers forever."""
    a, b = 0, 1                # the two most recent numbers
    while True:                # infinite - safe because generators are lazy
        yield a
        a, b = b, a + b        # tuple unpacking updates both at once (Day 10)

# NOTE: Python ints never overflow, so this keeps going into huge numbers.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Cleaning pipeline
# -----------------------------------------------------------------------------
def clean_lines(lines):
    """Yield stripped lines, skipping blanks and '#' comments."""
    for line in lines:
        line = line.strip()                      # remove spaces and "\n"
        if not line or line.startswith("#"):     # empty string is falsy
            continue
        yield line

# PRO VERSION: as a chained pair of generator expressions:
#     stripped = (line.strip() for line in lines)
#     return (line for line in stripped if line and not line.startswith("#"))
# (Same laziness - but the def version is easier to debug and extend.)


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Flatten with yield from
# -----------------------------------------------------------------------------
def flatten(items):
    """Yield every non-list/tuple value from nested lists and tuples."""
    for item in items:
        if isinstance(item, (list, tuple)):   # a container: go inside it
            yield from flatten(item)          # the recursive call yields its own items
        else:
            yield item                        # strings are NOT checked, so they stay whole

# GOTCHA: checking "is it iterable?" instead of list/tuple would recurse
#         forever on strings - "a" is iterable and its only item is "a"!
# PRO TIP: recursion depth is limited (~1000). For extremely deep nesting use
#          an explicit stack of iterators instead of recursion.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Running average with send()
# -----------------------------------------------------------------------------
def averager():
    """Coroutine: send numbers in, get the running average back."""
    total = 0.0
    count = 0
    average = None                # what we yield on priming
    while True:
        number = yield average    # yield the current average, wait for a number
        total += number
        count += 1
        average = total / count

# HOW IT FLOWS:
#   next(avg)       -> runs to the first `yield average` and yields None
#   avg.send(10)    -> `number` becomes 10, loop runs, yields 10.0
#   avg.send(20)    -> `number` becomes 20, yields 15.0 ...
# PRO TIP: async/await (Day 45) grew out of exactly this send() mechanism.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Round-robin interleave
# -----------------------------------------------------------------------------
def interleave(*iterables):
    """Yield one item from each iterable in turn until all are exhausted."""
    from collections import deque

    # A queue of live iterators. Take one from the front, get an item, and
    # put it at the back - exhausted ones are simply not put back.
    iterators = deque(iter(it) for it in iterables)
    while iterators:
        iterator = iterators.popleft()
        try:
            item = next(iterator)
        except StopIteration:
            continue                 # this one is finished - drop it
        yield item
        iterators.append(iterator)   # back of the line for its next turn

# PRO VERSION: the itertools docs "roundrobin" recipe uses cycle + islice.
# GOTCHA: zip() stops at the shortest input and zip_longest pads with a fill
#         value - neither "skips" exhausted inputs, which is why we need this.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
import inspect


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
    assert first_n("python", 3) == ["p", "y", "t"], "expected ['p', 'y', 't']"
    assert first_n([1], 5) == [1], "fewer items than n -> all of them"
    assert first_n(itertools.count(), 3) == [0, 1, 2], "should stop after n items (even if infinite)"


def _test_ex2():
    assert inspect.isgeneratorfunction(countdown), "countdown must use yield"
    assert list(countdown(3)) == [3, 2, 1], "expected [3, 2, 1]"
    assert list(countdown(0)) == [], "countdown(0) yields nothing"


def _test_ex3():
    result = squares(4)
    assert inspect.isgenerator(result), "return a generator expression ( ... ), not a list"
    assert list(result) == [0, 1, 4, 9], "expected [0, 1, 4, 9]"


def _test_ex4():
    gen = fibonacci()
    assert inspect.isgenerator(gen), "fibonacci() must be a generator"
    assert list(itertools.islice(gen, 10)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34], "wrong sequence"
    assert next(itertools.islice(fibonacci(), 100, None)) == 354224848179261915075, "the 100th number is wrong"


def _test_ex5():
    lines = ["  apple ", "", "# comment", "banana", "   ", "  #also skip", "cherry\n"]
    gen = clean_lines(lines)
    assert inspect.isgenerator(gen), "clean_lines must be a generator"
    assert list(gen) == ["apple", "banana", "cherry"], "expected ['apple', 'banana', 'cherry']"


def _test_ex6():
    gen = flatten([1, [2, (3, [4])], "hi", [[[]]], 5])
    assert inspect.isgenerator(gen), "flatten must be a generator"
    assert list(gen) == [1, 2, 3, 4, "hi", 5], "expected [1, 2, 3, 4, 'hi', 5]"


def _test_ex7():
    avg = averager()
    assert inspect.isgenerator(avg), "averager() must be a generator"
    assert next(avg) is None, "priming with next() should yield None"
    results = [avg.send(10), avg.send(20), avg.send(60)]
    assert results == [10.0, 15.0, 30.0], f"expected [10.0, 15.0, 30.0], got {results}"


def _test_ex8():
    gen = interleave("abc", [1, 2], "XYZW")
    assert inspect.isgenerator(gen), "interleave must be a generator"
    assert list(gen) == ["a", 1, "X", "b", 2, "Y", "c", "Z", "W"], "wrong order"
    lazy = interleave(itertools.count(), "ab")
    assert list(itertools.islice(lazy, 5)) == [0, "a", 1, "b", 2], "should work with an infinite iterable"
    assert list(interleave()) == [], "no iterables -> nothing"


if __name__ == "__main__":
    print("Day 27 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Take the first N", _test_ex1),
        _check("Exercise 2 - Countdown generator", _test_ex2),
        _check("Exercise 3 - Squares generator expression", _test_ex3),
        _check("Exercise 4 - Infinite Fibonacci", _test_ex4),
        _check("Exercise 5 - Cleaning pipeline", _test_ex5),
        _check("Exercise 6 - Flatten with yield from", _test_ex6),
        _check("Exercise 7 - Running average with send()", _test_ex7),
        _check("Exercise 8 - Round-robin interleave", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
