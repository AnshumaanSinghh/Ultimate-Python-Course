"""
Day 27 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Several exercises must be GENERATORS (use `yield`) - the self-check tests
that they are lazy, not just that they return the right values.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import itertools


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Take the first N with next()
# -----------------------------------------------------------------------------
def first_n(iterable, n):
    """Return a list of the first `n` items of any iterable, using iter() and
    next() (no slicing). If there are fewer than n items, return them all.

    >>> first_n("python", 3)
    ['p', 'y', 't']
    >>> first_n([1], 5)
    [1]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Countdown generator
# -----------------------------------------------------------------------------
def countdown(n):
    """A GENERATOR that yields n, n-1, ..., 1 (nothing if n < 1).

    >>> list(countdown(3))
    [3, 2, 1]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Squares generator expression
# -----------------------------------------------------------------------------
def squares(n):
    """Return a GENERATOR EXPRESSION producing 0*0, 1*1, ..., (n-1)*(n-1).
    (One line: return ( ... for ... in ...).)

    >>> list(squares(4))
    [0, 1, 4, 9]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Infinite Fibonacci
# -----------------------------------------------------------------------------
def fibonacci():
    """An INFINITE generator of Fibonacci numbers: 0, 1, 1, 2, 3, 5, 8, ...

    >>> list(itertools.islice(fibonacci(), 7))
    [0, 1, 1, 2, 3, 5, 8]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Cleaning pipeline
# -----------------------------------------------------------------------------
def clean_lines(lines):
    """A GENERATOR that yields each line stripped of surrounding whitespace,
    skipping blank lines and lines that start with '#' (after stripping).

    >>> list(clean_lines(["  a ", "", "# note", "b"]))
    ['a', 'b']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Flatten with yield from
# -----------------------------------------------------------------------------
def flatten(items):
    """A GENERATOR that yields every non-list/non-tuple value from arbitrarily
    nested lists and tuples, in order. Strings are NOT split into characters.

    >>> list(flatten([1, [2, (3, [4])], "hi"]))
    [1, 2, 3, 4, 'hi']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Running average with send()
# -----------------------------------------------------------------------------
def averager():
    """A generator-based coroutine. After priming it with next(), each
    .send(number) returns the average of all numbers sent so far.
    The value yielded on priming is None.

    >>> avg = averager()
    >>> next(avg) is None
    True
    >>> avg.send(10), avg.send(20), avg.send(60)
    (10.0, 15.0, 30.0)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Round-robin interleave
# -----------------------------------------------------------------------------
def interleave(*iterables):
    """A GENERATOR that takes one item from each iterable in turn, skipping
    iterables that have run out, until all are exhausted. Must be lazy, so it
    works with infinite iterables too.

    >>> list(interleave("abc", [1, 2], "XYZW"))
    ['a', 1, 'X', 'b', 2, 'Y', 'c', 'Z', 'W']
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    print("Day 27 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
