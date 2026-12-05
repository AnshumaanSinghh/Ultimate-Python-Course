"""
Day 35 - Exercises
==================

How to work through this file
-----------------------------
1. Replace every `pass  # TODO: write your code here` with real code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import math
from functools import total_ordering


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - __str__ and __repr__
# -----------------------------------------------------------------------------
class Book:
    """
    >>> b = Book("Dune", "Frank Herbert")
    >>> str(b)
    'Dune by Frank Herbert'
    >>> repr(b)
    "Book('Dune', 'Frank Herbert')"
    """

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        pass  # TODO: write your code here

    def __repr__(self):
        pass  # TODO: write your code here (hint: !r adds the quotes)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Money: equality and hashing
# (You'll add more methods to this same class in Exercise 7.)
# -----------------------------------------------------------------------------
class Money:
    """An amount of money in a currency.

    Exercise 2:
      - __eq__: equal when BOTH amount and currency match. For anything that
        isn't a Money, return NotImplemented.
      - __hash__: consistent with __eq__ (hash the same two fields).

    Exercise 7 (🔴, do it later):
      - __add__: Money + Money with the SAME currency -> new Money (amount
        rounded to 2 decimals). Different currencies -> raise ValueError.
        Anything else -> NotImplemented.
      - __radd__: make sum([...]) work (sum starts with 0): when other == 0
        return self, otherwise NotImplemented.
      - __bool__: False when the amount is 0.
    """

    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    def __eq__(self, other):
        pass  # TODO: Exercise 2

    def __hash__(self):
        pass  # TODO: Exercise 2

    def __add__(self, other):
        pass  # TODO: Exercise 7

    def __radd__(self, other):
        pass  # TODO: Exercise 7

    def __bool__(self):
        pass  # TODO: Exercise 7


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Container protocol
# -----------------------------------------------------------------------------
class Playlist:
    """Make len(p), p[index], p[start:stop] and `song in p` work by delegating
    to the internal list self._songs.
    """

    def __init__(self, songs):
        self._songs = list(songs)

    def __len__(self):
        pass  # TODO: write your code here

    def __getitem__(self, index):
        pass  # TODO: write your code here

    def __contains__(self, song):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Vector2D operator overloading
# -----------------------------------------------------------------------------
class Vector2D:
    """
    >>> Vector2D(1, 2) + Vector2D(3, 4)
    Vector2D(4, 6)
    >>> 2 * Vector2D(1, 2)
    Vector2D(2, 4)
    >>> abs(Vector2D(3, 4))
    5.0

    - __repr__  -> 'Vector2D(1, 2)'
    - __eq__    -> compare x and y (NotImplemented for non-vectors)
    - __add__ / __sub__ -> new vector (NotImplemented for non-vectors)
    - __mul__   -> multiply by an int/float (NotImplemented otherwise)
    - __rmul__  -> so that 2 * v works too
    - __abs__   -> the length: sqrt(x**2 + y**2)
    Operators must return NEW vectors and never change self.
    """

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        pass  # TODO: write your code here

    def __eq__(self, other):
        pass  # TODO: write your code here

    def __add__(self, other):
        pass  # TODO: write your code here

    def __sub__(self, other):
        pass  # TODO: write your code here

    def __mul__(self, scalar):
        pass  # TODO: write your code here

    def __rmul__(self, scalar):
        pass  # TODO: write your code here

    def __abs__(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Sortable Version with total_ordering
# -----------------------------------------------------------------------------
@total_ordering
class Version:
    """A version number like '1.10.2' that compares NUMERICALLY.

    - __init__: store self.text and self.parts = a tuple of ints, e.g. (1, 10, 2)
    - __eq__ and __lt__: compare self.parts (NotImplemented for non-Versions)
    - __hash__: consistent with __eq__
    @total_ordering then provides <=, > and >= for free.

    >>> sorted([Version("1.10"), Version("1.2")])
    [Version('1.2'), Version('1.10')]
    """

    def __init__(self, text):
        pass  # TODO: write your code here

    def __repr__(self):
        return f"Version({self.text!r})"

    def __eq__(self, other):
        pass  # TODO: write your code here

    def __lt__(self, other):
        pass  # TODO: write your code here

    def __hash__(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A re-iterable Countdown
# -----------------------------------------------------------------------------
class Countdown:
    """Iterating gives start, start-1, ..., 1.

    - __iter__: write it as a generator (use `yield`) so the countdown can be
      looped over MANY times.
    - __len__: the number of values (start, or 0 if start is negative).

    >>> list(Countdown(3))
    [3, 2, 1]
    """

    def __init__(self, start):
        self.start = start

    def __iter__(self):
        pass  # TODO: write your code here

    def __len__(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Money that works with sum() and bool()
# Go back to the Money class above and implement __add__, __radd__, __bool__.
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A callable Polynomial
# -----------------------------------------------------------------------------
class Polynomial:
    """A polynomial stored as coefficients, LOWEST degree first:
    Polynomial([1, 2, 3]) means 1 + 2x + 3x^2.

    - __init__: store self.coefficients as a TUPLE with trailing zeros removed
      ([1, 2, 0, 0] -> (1, 2); [0, 0] -> ()).
    - __repr__: 'Polynomial([1, 2, 3])'
    - __call__(x): evaluate the polynomial at x  (p(2) for [1, 2, 3] is 17)
    - __eq__: compare coefficients (NotImplemented for non-polynomials)
    - __add__: add another Polynomial (coefficient by coefficient - they may
      have different lengths) or a number (added to the constant term).
      Return NotImplemented for anything else.
    - __radd__: so that 4 + p and sum([p, q]) work.
    """

    def __init__(self, coefficients):
        pass  # TODO: write your code here

    def __repr__(self):
        pass  # TODO: write your code here

    def __call__(self, x):
        pass  # TODO: write your code here

    def __eq__(self, other):
        pass  # TODO: write your code here

    def __add__(self, other):
        pass  # TODO: write your code here

    def __radd__(self, other):
        pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
import itertools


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
    b = Book("Dune", "Frank Herbert")
    assert str(b) == "Dune by Frank Herbert", "str(book) should be 'Dune by Frank Herbert'"
    assert repr(b) == "Book('Dune', 'Frank Herbert')", "repr(book) should be \"Book('Dune', 'Frank Herbert')\""
    assert str([b]) == "[Book('Dune', 'Frank Herbert')]", "a list of books should show each with __repr__"


def _test_ex2():
    assert Money(5, "USD") == Money(5, "USD"), "same amount and currency should be equal"
    assert Money(5, "USD") != Money(5, "EUR"), "different currencies should not be equal"
    assert Money(5, "USD") != Money(6, "USD"), "different amounts should not be equal"
    assert Money(5).__eq__(5) is NotImplemented, "comparing with a non-Money should return NotImplemented"
    assert Money(5) != 5, "Money(5) should not equal the number 5"
    assert len({Money(1), Money(1), Money(2)}) == 2, "equal Money objects should collapse in a set"
    assert hash(Money(3, "EUR")) == hash(Money(3, "EUR")), "equal objects need equal hashes"


def _test_ex3():
    p = Playlist(["a", "b", "c", "d"])
    assert len(p) == 4, "len(playlist) should be 4"
    assert p[0] == "a" and p[-1] == "d", "indexing should work, including -1"
    assert p[1:3] == ["b", "c"], "slicing p[1:3] should give ['b', 'c']"
    assert "c" in p and "z" not in p, "'in' should work"
    # islice caps the loop at 10 items, so a buggy __getitem__ can't loop forever.
    looped = list(itertools.islice(p, 10))
    assert looped == ["a", "b", "c", "d"], "looping should work (__getitem__ must raise IndexError at the end)"


def _test_ex4():
    a, b = Vector2D(1, 2), Vector2D(3, 4)
    assert repr(a) == "Vector2D(1, 2)", f"repr -> {repr(a)!r}"
    assert a + b == Vector2D(4, 6), "Vector2D(1, 2) + Vector2D(3, 4) should be Vector2D(4, 6)"
    assert b - a == Vector2D(2, 2), "b - a should be Vector2D(2, 2)"
    assert a * 3 == Vector2D(3, 6) and 3 * a == Vector2D(3, 6), "a * 3 and 3 * a should be Vector2D(3, 6)"
    assert abs(b) == 5.0, "abs(Vector2D(3, 4)) should be 5.0"
    assert (a.x, a.y) == (1, 2), "operators must not change the original vector"
    assert a.__add__(5) is NotImplemented, "adding a non-vector should return NotImplemented"
    assert a.__mul__("x") is NotImplemented, "multiplying by a non-number should return NotImplemented"
    assert a != (1, 2), "a vector is not equal to a tuple"


def _test_ex5():
    texts = [v.text for v in sorted([Version("1.10"), Version("1.2"), Version("1.9.1")])]
    assert texts == ["1.2", "1.9.1", "1.10"], f"sorted versions -> {texts!r}"
    assert Version("2.0") == Version("2.0"), "equal versions should be =="
    assert Version("1.2") < Version("1.10"), "1.2 < 1.10 numerically"
    assert Version("1.10") >= Version("1.9"), ">= should work (from total_ordering)"
    assert Version("1.0").__eq__("1.0") is NotImplemented, "comparing with a str should return NotImplemented"
    assert len({Version("1.0"), Version("1.0")}) == 1, "versions should be hashable and dedupe in a set"
    assert max([Version("0.9"), Version("0.10")]).text == "0.10", "max() should pick 0.10"


def _test_ex6():
    c = Countdown(3)
    assert list(c) == [3, 2, 1], f"list(Countdown(3)) -> {list(c)!r}"
    assert list(c) == [3, 2, 1], "looping a second time must work too (use a generator)"
    assert len(c) == 3, "len(Countdown(3)) should be 3"
    assert list(Countdown(0)) == [] and len(Countdown(-2)) == 0, "zero/negative start -> empty"


def _test_ex7():
    total = Money(1.10) + Money(2.20)
    assert isinstance(total, Money) and total.amount == 3.3 and total.currency == "USD", \
        f"Money(1.10) + Money(2.20) should be Money(3.3, 'USD'), got {total!r}"
    try:
        Money(1, "USD") + Money(1, "EUR")
        assert False, "adding different currencies should raise ValueError"
    except ValueError:
        pass
    assert Money(1).__add__(5) is NotImplemented, "Money + number should return NotImplemented"
    summed = sum([Money(1.5, "EUR"), Money(2.25, "EUR"), Money(1, "EUR")])
    assert isinstance(summed, Money) and (summed.amount, summed.currency) == (4.75, "EUR"), \
        f"sum(...) should be Money(4.75, 'EUR'), got {summed!r}"
    assert bool(Money(0)) is False and bool(Money(0.01)) is True, "bool(Money(0)) should be False"


def _test_ex8():
    p = Polynomial([1, 2, 3])
    assert getattr(p, "coefficients", None) == (1, 2, 3), "coefficients should be stored as a tuple"
    assert repr(p) == "Polynomial([1, 2, 3])", f"repr -> {repr(p)!r}"
    assert p(2) == 17 and p(0) == 1, "p(2) should be 17 and p(0) should be 1"
    assert Polynomial([1, 2, 0, 0]).coefficients == (1, 2), "trailing zeros should be removed"
    assert Polynomial([1, 2]) + Polynomial([0, 0, 5]) == Polynomial([1, 2, 5]), "adding different lengths"
    assert Polynomial([1, 2, 3]) + Polynomial([0, 0, -3]) == Polynomial([1, 2]), "result should drop trailing zeros"
    assert p + 4 == Polynomial([5, 2, 3]) and 4 + p == Polynomial([5, 2, 3]), "p + 4 and 4 + p"
    assert sum([Polynomial([1]), Polynomial([0, 1])]) == Polynomial([1, 1]), "sum() of polynomials"
    assert Polynomial([0, 0]) == Polynomial([]), "zero polynomials should be equal"
    assert p.__add__("x") is NotImplemented, "adding a str should return NotImplemented"


if __name__ == "__main__":
    print("Day 35 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - __str__ / __repr__", _test_ex1),
        _check("Exercise 2 - Money equality & hash", _test_ex2),
        _check("Exercise 3 - Playlist container", _test_ex3),
        _check("Exercise 4 - Vector2D operators", _test_ex4),
        _check("Exercise 5 - Version ordering", _test_ex5),
        _check("Exercise 6 - Countdown iteration", _test_ex6),
        _check("Exercise 7 - Money sum() and bool()", _test_ex7),
        _check("Exercise 8 - Callable Polynomial", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
