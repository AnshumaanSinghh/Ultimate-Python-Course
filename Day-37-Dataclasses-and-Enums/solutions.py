"""
Day 37 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

from dataclasses import FrozenInstanceError, dataclass, field
from enum import Enum, Flag, auto


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Point
# -----------------------------------------------------------------------------
# Annotated class variables become fields. Giving them a value makes that value
# the default, so Point() works with no arguments.
@dataclass
class Point:
    x: float = 0.0
    y: float = 0.0

# PRO VERSION: for a small immutable value you might write
#     @dataclass(frozen=True, slots=True)
# frozen makes it hashable (usable as a dict key); slots saves memory when you
# create millions of points.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Color enum
# -----------------------------------------------------------------------------
# Each class attribute becomes a member. Color(2) looks a member up by VALUE,
# Color["RED"] looks it up by NAME.
class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Shopping cart
# -----------------------------------------------------------------------------
# default_factory=list calls list() for EVERY new cart, so each cart gets its
# own fresh list. (items: list = [] is rejected by dataclasses for that reason.)
@dataclass
class ShoppingCart:
    owner: str
    items: list[str] = field(default_factory=list)

    def add(self, item):
        # Dataclasses are normal classes - you can add any methods you like.
        self.items.append(item)


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Frozen temperature
# -----------------------------------------------------------------------------
# frozen=True blocks assignment after __init__ and (because eq=True too) makes
# the class hashable, so equal temperatures collapse into one set entry.
# A @property is computed on demand, so it can never go stale.
@dataclass(frozen=True)
class Temperature:
    celsius: float

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Products sorted by price
# -----------------------------------------------------------------------------
# order=True compares instances as tuples of their fields in declaration order.
# Putting sort_index FIRST means price is compared before anything else.
# init=False keeps it out of the constructor; repr=False hides it from print().
@dataclass(order=True)
class Product:
    sort_index: float = field(init=False, repr=False)
    name: str
    price: float

    def __post_init__(self):
        self.sort_index = self.price

# PRO VERSION: often simpler - don't make the class orderable at all, and pass
# a key when sorting:   sorted(products, key=lambda p: p.price)
# or with the standard library:   sorted(products, key=operator.attrgetter("price"))
# Use order=True only when there is ONE obvious natural ordering.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Traffic light
# -----------------------------------------------------------------------------
# list(TrafficLight) gives the members in definition order. We find our own
# position and step forward, wrapping around with % (modulo).
class TrafficLight(Enum):
    RED = auto()
    GREEN = auto()
    YELLOW = auto()

    def next(self):
        members = list(TrafficLight)
        position = members.index(self)
        return members[(position + 1) % len(members)]

# PRO VERSION: a dict lookup states the transitions explicitly, which reads
# better when the order isn't simply "the next one in the list":
#     _NEXT = {RED: GREEN, GREEN: YELLOW, YELLOW: RED}   (built after the class)


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Permissions with Flag
# -----------------------------------------------------------------------------
# auto() in a Flag produces powers of two (1, 2, 4), so each member is one bit.
class Permission(Flag):
    READ = auto()
    WRITE = auto()
    EXECUTE = auto()


def can(granted, required):
    # `required in granted` is True when every bit of `required` is set in
    # `granted`. Under the hood that's (granted & required) == required.
    return required in granted


_LETTERS = {"r": Permission.READ, "w": Permission.WRITE, "x": Permission.EXECUTE}


def parse_permissions(text):
    result = Permission(0)          # the "empty" flag: no bits set
    for letter in text.lower():
        if letter not in _LETTERS:
            raise ValueError(f"unknown permission letter: {letter!r}")
        result |= _LETTERS[letter]  # switch that bit on
    return result

# PRO VERSION: functools.reduce + operator.or_ folds the letters in one line:
#     reduce(operator.or_, (_LETTERS[c] for c in text.lower()), Permission(0))
# but the explicit loop gives a clearer error message, which matters for input
# parsing.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Invoice with validation
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class LineItem:
    description: str
    unit_price: float
    quantity: int = 1

    def __post_init__(self):
        # Validation only READS fields, so it's fine in a frozen class.
        # (To SET a field in a frozen __post_init__ you'd need the escape hatch
        #  object.__setattr__(self, "name", value).)
        if self.quantity < 1:
            raise ValueError("quantity must be at least 1")
        if self.unit_price < 0:
            raise ValueError("unit_price can't be negative")

    @property
    def subtotal(self):
        return self.unit_price * self.quantity


@dataclass
class Invoice:
    customer: str
    items: list[LineItem] = field(default_factory=list)
    total: float = field(init=False)

    def __post_init__(self):
        # Starting sum() at 0.0 makes an empty invoice total a float, not an int.
        # round(..., 2) avoids floating-point noise like 8.499999999.
        self.total = round(sum((item.subtotal for item in self.items), 0.0), 2)

# PRO VERSION: real money code uses decimal.Decimal instead of float, because
# binary floats can't represent 0.1 exactly. Also consider making total a
# @property so it stays correct if items change after creation.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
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
    p = Point(1.5, 2.0)
    assert (p.x, p.y) == (1.5, 2.0), "Point(1.5, 2.0) should have x=1.5, y=2.0"
    assert Point() == Point(0.0, 0.0), "Point() should equal Point(0.0, 0.0)"
    assert repr(p) == "Point(x=1.5, y=2.0)", f"repr should be 'Point(x=1.5, y=2.0)', got {p!r}"


def _test_ex2():
    assert Color(2) is Color.GREEN, "Color(2) should be Color.GREEN"
    assert Color["RED"].value == 1, "Color.RED should have value 1"
    assert [c.name for c in Color] == ["RED", "GREEN", "BLUE"], "members should be RED, GREEN, BLUE in order"


def _test_ex3():
    a = ShoppingCart("Ana")
    b = ShoppingCart("Ben")
    a.add("apple")
    assert a.items == ["apple"], "after a.add('apple'), a.items should be ['apple']"
    assert b.items == [], "carts must not share their items list (use default_factory=list)"
    assert ShoppingCart("Cy", ["tea"]).items == ["tea"], "items can be passed in"


def _test_ex4():
    t = Temperature(100)
    assert t.fahrenheit == 212.0, "Temperature(100).fahrenheit should be 212.0"
    assert Temperature(0).fahrenheit == 32.0, "Temperature(0).fahrenheit should be 32.0"
    try:
        t.celsius = 5
    except FrozenInstanceError:
        pass
    else:
        raise AssertionError("assigning t.celsius should raise FrozenInstanceError (frozen=True)")
    assert len({Temperature(20), Temperature(20)}) == 1, "equal temperatures should be hashable and dedupe in a set"


def _test_ex5():
    pen, mug, book = Product("Pen", 2.5), Product("Mug", 1.0), Product("Book", 12.0)
    names = [p.name for p in sorted([pen, book, mug])]
    assert names == ["Mug", "Pen", "Book"], f"sorted products should be Mug, Pen, Book - got {names}"
    assert "sort_index" not in repr(pen), "sort_index should be hidden from repr (repr=False)"
    assert pen.price == 2.5, "Product('Pen', 2.5).price should be 2.5"


def _test_ex6():
    assert TrafficLight.RED.next() is TrafficLight.GREEN, "RED.next() should be GREEN"
    assert TrafficLight.GREEN.next() is TrafficLight.YELLOW, "GREEN.next() should be YELLOW"
    assert TrafficLight.YELLOW.next() is TrafficLight.RED, "YELLOW.next() should be RED"


def _test_ex7():
    rw = Permission.READ | Permission.WRITE
    assert can(rw, Permission.READ) is True, "READ|WRITE includes READ"
    assert can(Permission.READ, rw) is False, "READ alone does not include WRITE"
    assert can(rw, rw) is True, "a set of permissions includes itself"
    assert parse_permissions("rx") == Permission.READ | Permission.EXECUTE, "'rx' -> READ|EXECUTE"
    assert parse_permissions("RWX") == Permission.READ | Permission.WRITE | Permission.EXECUTE, "case is ignored"
    assert parse_permissions("") == Permission(0), "'' -> Permission(0)"
    try:
        parse_permissions("rz")
    except ValueError:
        pass
    else:
        raise AssertionError("parse_permissions('rz') should raise ValueError")


def _test_ex8():
    invoice = Invoice("Ana", [LineItem("Pen", 1.25, 4), LineItem("Pad", 3.5)])
    assert invoice.total == 8.5, f"total should be 8.5, got {invoice.total}"
    assert Invoice("Ben").total == 0, "an empty invoice should total 0"
    assert LineItem("Pen", 1.25, 4).subtotal == 5.0, "subtotal should be unit_price * quantity"
    for bad in (lambda: LineItem("X", 1.0, 0), lambda: LineItem("Y", -1.0)):
        try:
            bad()
        except ValueError:
            continue
        raise AssertionError("LineItem must raise ValueError for quantity < 1 or unit_price < 0")


if __name__ == "__main__":
    print("Day 37 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Point", _test_ex1),
        _check("Exercise 2 - Color enum", _test_ex2),
        _check("Exercise 3 - Shopping cart", _test_ex3),
        _check("Exercise 4 - Frozen temperature", _test_ex4),
        _check("Exercise 5 - Products sorted by price", _test_ex5),
        _check("Exercise 6 - Traffic light", _test_ex6),
        _check("Exercise 7 - Permissions with Flag", _test_ex7),
        _check("Exercise 8 - Invoice with validation", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
