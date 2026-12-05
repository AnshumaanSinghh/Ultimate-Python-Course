"""
Day 35 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import math
from functools import total_ordering
from itertools import zip_longest


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - __str__ and __repr__
# -----------------------------------------------------------------------------
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        # Friendly text for end users (print, str()).
        return f"{self.title} by {self.author}"

    def __repr__(self):
        # !r calls repr() on each value, so strings get their quotes - and the
        # result looks like the code that would recreate the object.
        # PRO TIP: type(self).__name__ keeps the repr right for subclasses.
        return f"{type(self).__name__}({self.title!r}, {self.author!r})"


# -----------------------------------------------------------------------------
# Exercises 2 & 7 - Money
# -----------------------------------------------------------------------------
class Money:
    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __repr__(self):
        return f"Money({self.amount!r}, {self.currency!r})"

    # --- Exercise 2 🟢 -------------------------------------------------------
    def __eq__(self, other):
        if not isinstance(other, Money):
            # NotImplemented (not False!) lets Python ask the OTHER object.
            # If nobody knows, == falls back to identity -> False anyway.
            return NotImplemented
        # Comparing tuples checks both fields in one go.
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __hash__(self):
        # Hash EXACTLY the fields __eq__ compares, so equal objects always get
        # equal hashes. Hashing a tuple combines the parts for us.
        return hash((self.amount, self.currency))

    # GOTCHA: this object is hashable but its attributes can still be changed.
    # Changing amount while it sits in a set "loses" it. Day 37's
    # @dataclass(frozen=True) makes value objects like this truly immutable.

    # --- Exercise 7 🔴 -------------------------------------------------------
    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented          # let Python try other.__radd__ / raise TypeError
        if other.currency != self.currency:
            # A real error, not "I don't know how": adding USD to EUR is a bug.
            raise ValueError(f"can't add {self.currency} and {other.currency}")
        return Money(round(self.amount + other.amount, 2), self.currency)

    def __radd__(self, other):
        # sum() starts from 0, so the first step is 0 + Money(...).
        # int.__add__ returns NotImplemented -> Python calls Money.__radd__(0).
        if other == 0:
            return self
        return NotImplemented

    def __bool__(self):
        # Without __bool__ (and without __len__) every object would be truthy.
        return self.amount != 0

    # PRO VERSION: sum(items, Money(0, "EUR")) avoids needing __radd__, and
    # decimal.Decimal amounts avoid float rounding entirely.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Container protocol
# -----------------------------------------------------------------------------
class Playlist:
    def __init__(self, songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, index):
        # Delegating means slices (p[1:3]) and negative indexes work for free,
        # because the list already handles both.
        return self._songs[index]

    def __contains__(self, song):
        return song in self._songs

    # NOTE: we never wrote __iter__, yet `for song in playlist` works. If there's
    # no __iter__, Python falls back to calling __getitem__(0), (1), (2)...
    # until IndexError. That's the "old sequence protocol".
    # PRO TIP: an explicit __iter__ is clearer and faster:
    #     def __iter__(self): return iter(self._songs)


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Vector2D operator overloading
# -----------------------------------------------------------------------------
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector2D({self.x!r}, {self.y!r})"

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)   # NEW object

    def __sub__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        # GOTCHA: bool is a subclass of int, so v * True works - usually harmless.
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector2D(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar):
        # 3 * v: int doesn't know vectors, returns NotImplemented, then Python
        # calls v.__rmul__(3). Scalar multiplication commutes, so reuse __mul__.
        return self.__mul__(scalar)

    def __abs__(self):
        return math.hypot(self.x, self.y)

    # PRO VERSION: numbers.Real instead of (int, float) also accepts Fraction
    # and Decimal-like types:  from numbers import Real; isinstance(scalar, Real)


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Sortable Version with total_ordering
# -----------------------------------------------------------------------------
@total_ordering
class Version:
    def __init__(self, text):
        self.text = text
        # Convert ONCE in __init__, not on every comparison - sorting compares
        # many times. Tuples of ints compare numerically, item by item:
        # (1, 2) < (1, 10) is True, while "1.2" < "1.10" is False.
        self.parts = tuple(int(part) for part in text.split("."))

    def __repr__(self):
        return f"Version({self.text!r})"

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts == other.parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts < other.parts

    def __hash__(self):
        return hash(self.parts)

    # PRO TIP: tuple comparison treats (1, 2) and (1, 2, 0) as different, so
    # "1.2" != "1.2.0". Real version libraries (packaging.version) strip
    # trailing zeros first. Try adding that as an extra challenge!


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A re-iterable Countdown
# -----------------------------------------------------------------------------
class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        # A generator function: every call to iter(countdown) creates a NEW
        # generator, so the object can be looped over again and again.
        current = self.start
        while current > 0:
            yield current
            current -= 1

    def __len__(self):
        return max(0, self.start)

    # GOTCHA: if __iter__ returned self (with a __next__ method keeping
    # position on the object), the second loop would produce nothing.
    # PRO VERSION: def __iter__(self): return iter(range(self.start, 0, -1))


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A callable Polynomial
# -----------------------------------------------------------------------------
class Polynomial:
    def __init__(self, coefficients):
        coefficients = list(coefficients)
        # Strip trailing zeros so equal polynomials always have equal tuples:
        # [1, 2, 0] and [1, 2] both mean 1 + 2x.
        while coefficients and coefficients[-1] == 0:
            coefficients.pop()
        self.coefficients = tuple(coefficients)   # immutable on purpose

    def __repr__(self):
        return f"Polynomial({list(self.coefficients)!r})"

    def __call__(self, x):
        # Horner's method: 1 + 2x + 3x^2 = 1 + x(2 + x(3)).
        # Walk from the HIGHEST coefficient down: n multiplications, no powers.
        result = 0
        for coefficient in reversed(self.coefficients):
            result = result * x + coefficient
        return result

    def __eq__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented
        return self.coefficients == other.coefficients

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = Polynomial([other])          # a number is a constant polynomial
        if not isinstance(other, Polynomial):
            return NotImplemented
        # zip_longest pads the shorter tuple with 0, so lengths can differ.
        summed = [a + b for a, b in zip_longest(self.coefficients, other.coefficients, fillvalue=0)]
        return Polynomial(summed)                # __init__ strips new trailing zeros

    def __radd__(self, other):
        # Addition commutes, so 4 + p == p + 4. sum() also lands here with 0.
        return self.__add__(other)

    # PRO TIP: we defined __eq__ but not __hash__, so polynomials are
    # unhashable. That's fine here; to allow them in sets, add
    #     def __hash__(self): return hash(self.coefficients)
    # (safe because coefficients is an immutable tuple).


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 35 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
