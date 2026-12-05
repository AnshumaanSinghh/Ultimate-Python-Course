"""
Day 36 - Exercises
==================

How to work through this file
-----------------------------
1. Replace every `pass  # TODO: write your code here` with real code.
   Some exercises also ask you to ADD a decorator or __slots__ - read the
   TODO comments carefully.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import hashlib
import math
from functools import cached_property


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Thermometer
# -----------------------------------------------------------------------------
class Thermometer:
    """
    - celsius: a property. The setter raises ValueError for values below
      -273.15 (absolute zero). __init__ must assign through the setter.
    - fahrenheit: a READ-ONLY computed property, rounded to 2 decimals.

    >>> t = Thermometer(25)
    >>> t.celsius, t.fahrenheit
    (25, 77.0)
    """

    def __init__(self, celsius):
        pass  # TODO: write your code here

    @property
    def celsius(self):
        pass  # TODO: write your code here

    @celsius.setter
    def celsius(self, value):
        pass  # TODO: write your code here

    @property
    def fahrenheit(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Person with a cleaned-up name
# -----------------------------------------------------------------------------
class Person:
    """
    - name: a property. The setter
        * raises TypeError if the value isn't a str
        * strips surrounding spaces
        * raises ValueError if the result is empty
      and stores the clean value in self._name.

    >>> p = Person("  Ana  ")
    >>> p.name
    'Ana'
    """

    def __init__(self, name):
        pass  # TODO: write your code here

    @property
    def name(self):
        pass  # TODO: write your code here

    @name.setter
    def name(self, value):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Circle with read/write diameter
# -----------------------------------------------------------------------------
class Circle:
    """
    - radius: property; setter raises ValueError unless radius > 0
    - area: read-only property, math.pi * r**2 rounded to 2 decimals
    - diameter: property; the setter changes the radius (diameter / 2)

    >>> c = Circle(1)
    >>> c.diameter = 10
    >>> c.radius, c.area
    (5.0, 78.54)
    """

    def __init__(self, radius):
        pass  # TODO: write your code here

    @property
    def radius(self):
        pass  # TODO: write your code here

    @radius.setter
    def radius(self, value):
        pass  # TODO: write your code here

    @property
    def area(self):
        pass  # TODO: write your code here

    @property
    def diameter(self):
        pass  # TODO: write your code here

    @diameter.setter
    def diameter(self, value):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - BankAccount with a name-mangled balance
# -----------------------------------------------------------------------------
class BankAccount:
    """
    - Store the balance in self.__balance (two underscores -> name mangling).
    - balance: READ-ONLY property returning it.
    - deposit(amount): amount must be > 0 (else ValueError); returns new balance.
    - withdraw(amount): amount must be > 0 and <= balance (else ValueError);
      returns new balance.

    >>> acc = BankAccount("Ana", 100)
    >>> acc.withdraw(30)
    70
    >>> acc.balance = 1000
    Traceback (most recent call last):
    AttributeError: ...
    """

    def __init__(self, owner, balance=0):
        pass  # TODO: write your code here

    @property
    def balance(self):
        pass  # TODO: write your code here

    def deposit(self, amount):
        pass  # TODO: write your code here

    def withdraw(self, amount):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Point with __slots__
# -----------------------------------------------------------------------------
class Point:
    """A memory-efficient 2-D point.

    - TODO: add __slots__ so that ONLY x and y can be set (no __dict__).
    - __init__(x, y) stores both.
    - distance_to_origin(): sqrt(x**2 + y**2)
    - moved(dx, dy): return a NEW Point shifted by dx, dy.
    """

    # TODO: add __slots__ here

    def __init__(self, x, y):
        pass  # TODO: write your code here

    def distance_to_origin(self):
        pass  # TODO: write your code here

    def moved(self, dx, dy):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A write-only password
# -----------------------------------------------------------------------------
class User:
    """
    - password: a WRITE-ONLY property:
        * reading user.password raises AttributeError("password is write-only")
        * setting it requires at least 8 characters (else ValueError), and
          stores ONLY the SHA-256 hex digest in self._password_hash:
              hashlib.sha256(value.encode("utf-8")).hexdigest()
    - check_password(candidate) -> True if it matches, else False.
    The plain password must never be stored on the object.
    """

    def __init__(self, username, password):
        self.username = username
        self.password = password          # goes through your setter

    @property
    def password(self):
        pass  # TODO: write your code here

    @password.setter
    def password(self, value):
        pass  # TODO: write your code here

    def check_password(self, candidate):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A reusable Positive descriptor
# -----------------------------------------------------------------------------
class Positive:
    """A descriptor that only accepts numbers > 0.

    - __set_name__(owner, name): remember the attribute name; store values
      under "_" + name on the instance.
    - __get__(obj, objtype=None): return the descriptor itself when obj is
      None (accessed on the class), otherwise the stored value.
    - __set__(obj, value): raise ValueError mentioning the attribute name if
      value <= 0, otherwise store it.
    """

    def __set_name__(self, owner, name):
        pass  # TODO: write your code here

    def __get__(self, obj, objtype=None):
        pass  # TODO: write your code here

    def __set__(self, obj, value):
        pass  # TODO: write your code here


class Order:  # PROVIDED - uses your descriptor
    quantity = Positive()
    price = Positive()

    def __init__(self, quantity, price):
        self.quantity = quantity
        self.price = price


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A cached, invalidated property
# -----------------------------------------------------------------------------
class Dataset:
    """
    - stats: TODO make it a cached_property. It returns
        {"count": ..., "mean": ..., "min": ..., "max": ...}
      (mean/min/max are None for an empty dataset) and adds 1 to
      self.computations every time it is actually computed.
    - add(value): append the value and INVALIDATE the cached stats so the
      next access recomputes (hint: the cache lives in self.__dict__).
    """

    def __init__(self, values=None):
        self.values = list(values or [])
        self.computations = 0

    def stats(self):  # TODO: make this a cached_property
        pass  # TODO: write your code here

    def add(self, value):
        pass  # TODO: write your code here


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


def _raises(exception_type, func):
    """True if calling func() raises exception_type."""
    try:
        func()
    except exception_type:
        return True
    return False


def _test_ex1():
    t = Thermometer(25)
    assert t.celsius == 25, f"celsius should be 25, got {t.celsius!r}"
    assert t.fahrenheit == 77.0, f"fahrenheit should be 77.0, got {t.fahrenheit!r}"
    t.celsius = -40
    assert t.fahrenheit == -40.0, "-40 C is -40 F"
    assert _raises(ValueError, lambda: setattr(t, "celsius", -300)), "celsius below -273.15 -> ValueError"
    assert _raises(ValueError, lambda: Thermometer(-500)), "__init__ must validate too"
    assert _raises(AttributeError, lambda: setattr(t, "fahrenheit", 10)), "fahrenheit must be read-only"


def _test_ex2():
    p = Person("  Ana  ")
    assert p.name == "Ana", f"name should be 'Ana', got {p.name!r}"
    p.name = " Bo "
    assert p.name == "Bo", "the setter should strip spaces"
    assert _raises(ValueError, lambda: setattr(p, "name", "   ")), "a blank name -> ValueError"
    assert _raises(TypeError, lambda: setattr(p, "name", 42)), "a non-str name -> TypeError"
    assert getattr(p, "_name", None) == "Bo", "store the clean value in self._name"


def _test_ex3():
    c = Circle(1)
    assert c.radius == 1 and c.area == 3.14, f"Circle(1): radius 1, area 3.14 - got {c.radius!r}, {c.area!r}"
    assert c.diameter == 2, "diameter should be 2 * radius"
    c.diameter = 10
    assert c.radius == 5.0 and c.area == 78.54, "after diameter = 10: radius 5.0, area 78.54"
    assert _raises(ValueError, lambda: setattr(c, "radius", 0)), "radius 0 -> ValueError"
    assert _raises(ValueError, lambda: setattr(c, "diameter", -4)), "a negative diameter -> ValueError"
    assert _raises(AttributeError, lambda: setattr(c, "area", 1)), "area must be read-only"


def _test_ex4():
    acc = BankAccount("Ana", 100)
    assert acc.balance == 100, f"balance should be 100, got {acc.balance!r}"
    assert acc.deposit(50) == 150 and acc.withdraw(30) == 120, "deposit/withdraw should return the new balance"
    assert _raises(ValueError, lambda: acc.withdraw(1000)), "overdraw -> ValueError"
    assert _raises(ValueError, lambda: acc.deposit(-1)), "negative deposit -> ValueError"
    assert _raises(AttributeError, lambda: setattr(acc, "balance", 10**6)), "balance must be read-only"
    assert _raises(AttributeError, lambda: acc.__balance), "acc.__balance should not exist outside the class"
    assert vars(acc).get("_BankAccount__balance") == 120, "store the balance in self.__balance (name-mangled)"


def _test_ex5():
    p = Point(3, 4)
    assert (getattr(p, "x", None), getattr(p, "y", None)) == (3, 4), "Point(3, 4) should store x and y"
    assert p.distance_to_origin() == 5.0, "distance_to_origin() of (3, 4) is 5.0"
    q = p.moved(1, -1)
    assert isinstance(q, Point) and (q.x, q.y) == (4, 3) and (p.x, p.y) == (3, 4), \
        "moved(1, -1) returns a NEW Point(4, 3) and leaves p alone"
    assert not hasattr(p, "__dict__"), "add __slots__ = ('x', 'y') so there is no __dict__"
    assert _raises(AttributeError, lambda: setattr(p, "z", 1)), "setting p.z should raise AttributeError"


def _test_ex6():
    user = User("ana", "correct-horse")
    expected = hashlib.sha256("correct-horse".encode("utf-8")).hexdigest()
    assert getattr(user, "_password_hash", None) == expected, "store the SHA-256 hex digest in _password_hash"
    assert "correct-horse" not in str(vars(user)), "the plain password must not be stored"
    try:
        user.password
        assert False, "reading user.password should raise AttributeError"
    except AttributeError as error:
        assert "write-only" in str(error), "the error message should say 'write-only'"
    assert user.check_password("correct-horse") is True, "the right password -> True"
    assert user.check_password("wrong") is False, "a wrong password -> False"
    assert _raises(ValueError, lambda: setattr(user, "password", "short")), "fewer than 8 characters -> ValueError"
    user.password = "new-password"
    assert user.check_password("new-password"), "changing the password should work"


def _test_ex7():
    order = Order(2, 9.99)
    assert (order.quantity, order.price) == (2, 9.99), "Order(2, 9.99) should store both values"
    assert isinstance(Order.quantity, Positive), "accessing Order.quantity on the class returns the descriptor"
    assert vars(order).get("_quantity") == 2, "store the value under '_quantity' on the instance"
    try:
        order.quantity = 0
        assert False, "quantity = 0 should raise ValueError"
    except ValueError as error:
        assert "quantity" in str(error), "the error message should mention 'quantity'"
    other = Order(5, 1.0)
    assert order.quantity == 2 and other.quantity == 5, "two orders must not share values"
    assert _raises(ValueError, lambda: Order(1, -3)), "a negative price -> ValueError"


def _test_ex8():
    assert isinstance(Dataset.__dict__.get("stats"), cached_property), "decorate stats with @cached_property"
    d = Dataset([2, 4, 6])
    assert d.stats == {"count": 3, "mean": 4.0, "min": 2, "max": 6}, f"stats -> {d.stats!r}"
    d.stats
    d.stats
    assert d.computations == 1, f"stats should be computed once, computations = {d.computations}"
    d.add(8)
    assert d.stats["count"] == 4 and d.stats["max"] == 8, "add() must invalidate the cache"
    assert d.computations == 2, "after add(), stats should be recomputed exactly once"
    d.add(1)
    d.add(1)
    assert d.stats["min"] == 1, "invalidation must also work when stats wasn't accessed in between"
    empty = Dataset()
    assert empty.stats == {"count": 0, "mean": None, "min": None, "max": None}, "empty dataset stats"


if __name__ == "__main__":
    print("Day 36 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Thermometer", _test_ex1),
        _check("Exercise 2 - Person.name", _test_ex2),
        _check("Exercise 3 - Circle.diameter", _test_ex3),
        _check("Exercise 4 - Name-mangled balance", _test_ex4),
        _check("Exercise 5 - Point with __slots__", _test_ex5),
        _check("Exercise 6 - Write-only password", _test_ex6),
        _check("Exercise 7 - Positive descriptor", _test_ex7),
        _check("Exercise 8 - Cached Dataset.stats", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
