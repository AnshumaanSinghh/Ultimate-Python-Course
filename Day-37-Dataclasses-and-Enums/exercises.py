"""
Day 37 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace the stub (the `pass  # TODO` lines) with
   your own code. Some stubs are classes, some are functions.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

from dataclasses import FrozenInstanceError, dataclass, field  # noqa: F401 (you'll need these)
from enum import Enum, Flag, auto  # noqa: F401


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Point
# Turn this class into a dataclass with two float fields, x and y, that both
# default to 0.0.
#     Point(1.5, 2.0)  ->  Point(x=1.5, y=2.0)
#     Point()          ->  Point(x=0.0, y=0.0)
# -----------------------------------------------------------------------------
class Point:
    pass  # TODO: add @dataclass above the class and declare the fields


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Color enum
# Create an Enum called Color with members RED = 1, GREEN = 2, BLUE = 3.
#     Color(2)       ->  Color.GREEN
#     Color["RED"]   ->  Color.RED
# -----------------------------------------------------------------------------
class Color(Enum):
    pass  # TODO: add the three members


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Shopping cart
# Make ShoppingCart a dataclass with:
#     owner: str
#     items: list[str] that defaults to a NEW empty list for every cart
# and a method add(item) that appends item to items.
# Two carts must never share the same list!
# -----------------------------------------------------------------------------
class ShoppingCart:
    pass  # TODO: dataclass with owner, items (default_factory) and add()


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Frozen temperature
# Make Temperature a FROZEN dataclass with one field, celsius: float, and a
# read-only property fahrenheit that returns celsius * 9 / 5 + 32.
#     Temperature(100).fahrenheit  ->  212.0
# Because it's frozen, `t.celsius = 5` must raise FrozenInstanceError, and
# Temperature objects can be put in a set.
# -----------------------------------------------------------------------------
class Temperature:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Products sorted by price
# Product is created as Product(name, price) - name FIRST - but sorting a list
# of products must order them by price (cheapest first).
# Use order=True plus a hidden sort_index field:
#     sort_index: float = field(init=False, repr=False)
# declared FIRST, and set it in __post_init__.
#     sorted([Product("Pen", 2.5), Product("Mug", 1.0)])  ->  Mug first
# Also: printing a product should NOT show sort_index.
# -----------------------------------------------------------------------------
class Product:
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Traffic light
# Create an Enum TrafficLight with members RED, GREEN, YELLOW (use auto()),
# and a method next() that returns the light that comes after it:
#     RED -> GREEN -> YELLOW -> RED
# -----------------------------------------------------------------------------
class TrafficLight(Enum):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Permissions with Flag
# a) Create a Flag called Permission with members READ, WRITE, EXECUTE.
# b) can(granted, required) returns True if `granted` includes ALL the
#    permissions in `required`.
#        can(Permission.READ | Permission.WRITE, Permission.READ)   -> True
#        can(Permission.READ, Permission.READ | Permission.WRITE)   -> False
# c) parse_permissions(text) turns a string like "rw" or "rwx" or "" into a
#    Permission value (r=READ, w=WRITE, x=EXECUTE). Ignore letter case.
#    Raise ValueError for any other letter.
#        parse_permissions("rx") -> Permission.READ | Permission.EXECUTE
#        parse_permissions("")   -> Permission(0)   (no permissions)
# -----------------------------------------------------------------------------
class Permission(Flag):
    pass  # TODO


def can(granted, required):
    pass  # TODO: write your code here


def parse_permissions(text):
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Invoice with validation
# a) LineItem: a FROZEN dataclass with description: str, unit_price: float,
#    quantity: int = 1. In __post_init__ raise ValueError if quantity < 1 or
#    unit_price < 0. Add a property `subtotal` (unit_price * quantity).
# b) Invoice: a dataclass with customer: str, items: list[LineItem] (default:
#    new empty list) and total: float = field(init=False) computed in
#    __post_init__ as the sum of the subtotals, rounded to 2 decimals.
#        Invoice("Ana", [LineItem("Pen", 1.25, 4), LineItem("Pad", 3.5)]).total -> 8.5
# Hint: frozen dataclasses CAN still define __post_init__ - you just can't
#       assign attributes in it (here you only need to read them).
# -----------------------------------------------------------------------------
class LineItem:
    pass  # TODO


class Invoice:
    pass  # TODO


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    print("Day 37 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
