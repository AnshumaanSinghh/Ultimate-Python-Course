"""
Day 36 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import hashlib
import hmac
import math
from functools import cached_property


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Thermometer
# -----------------------------------------------------------------------------
class Thermometer:
    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius):
        # Assign through the PROPERTY (no underscore) so the setter validates
        # the starting value too. Validation lives in exactly one place.
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < self.ABSOLUTE_ZERO:
            raise ValueError(f"{value} C is below absolute zero")
        self._celsius = value          # the real storage has an underscore

    @property
    def fahrenheit(self):
        # Computed on every access from the single source of truth (_celsius),
        # so it can never get out of sync. No setter -> read-only.
        return round(self._celsius * 9 / 5 + 32, 2)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Person with a cleaned-up name
# -----------------------------------------------------------------------------
class Person:
    def __init__(self, name):
        self.name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        # Check the TYPE first: " ".strip() on an int would crash with a less
        # helpful AttributeError.
        if not isinstance(value, str):
            raise TypeError(f"name must be a str, got {type(value).__name__}")
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("name can't be empty")
        self._name = cleaned


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Circle with read/write diameter
# -----------------------------------------------------------------------------
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError(f"radius must be positive, got {value}")
        self._radius = value

    @property
    def area(self):
        return round(math.pi * self._radius ** 2, 2)

    @property
    def diameter(self):
        return self._radius * 2

    @diameter.setter
    def diameter(self, value):
        # Delegate to the radius setter - its validation also protects the
        # diameter, with no duplicated checks. We store ONE number (the radius)
        # and derive everything else from it.
        self.radius = value / 2


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - BankAccount with a name-mangled balance
# -----------------------------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        # Inside the class, self.__balance is rewritten by the compiler to
        # self._BankAccount__balance. Outside, acc.__balance is NOT rewritten,
        # so it simply doesn't exist -> AttributeError.
        self.__balance = balance

    @property
    def balance(self):                 # getter only -> read-only from outside
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.__balance:
            raise ValueError(f"insufficient funds: balance {self.__balance}")
        self.__balance -= amount
        return self.__balance

    # NOTE: acc._BankAccount__balance still works - name mangling is NOT
    # security. A single underscore (self._balance) is the more common choice;
    # double underscores are mainly for avoiding clashes with subclasses.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Point with __slots__
# -----------------------------------------------------------------------------
class Point:
    # Fixed attribute names: no per-instance __dict__ (less memory), and a
    # typo like p.xx = 1 raises AttributeError instead of silently "working".
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to_origin(self):
        return math.hypot(self.x, self.y)

    def moved(self, dx, dy):
        # type(self)(...) instead of Point(...) keeps subclasses working.
        return type(self)(self.x + dx, self.y + dy)

    # PRO TIP: a subclass must declare its own __slots__ (even `__slots__ = ()`),
    # otherwise its instances get a __dict__ again and the savings disappear.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A write-only password
# -----------------------------------------------------------------------------
class User:
    MIN_LENGTH = 8

    def __init__(self, username, password):
        self.username = username
        self.password = password

    @property
    def password(self):
        # A getter that refuses: the property exists only so we can have a setter.
        raise AttributeError("password is write-only")

    @password.setter
    def password(self, value):
        if len(value) < self.MIN_LENGTH:
            raise ValueError(f"password must be at least {self.MIN_LENGTH} characters")
        # Store a one-way HASH, never the password itself.
        self._password_hash = self._hash(value)

    def check_password(self, candidate):
        # hmac.compare_digest compares in constant time, so an attacker can't
        # learn how many leading characters matched by timing the comparison.
        return hmac.compare_digest(self._password_hash, self._hash(candidate))

    @staticmethod
    def _hash(text):
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    # GOTCHA: plain SHA-256 is fine for learning but NOT for real passwords: it's
    # fast (easy to brute-force) and unsalted. Real systems use a slow, salted
    # algorithm, e.g. hashlib.scrypt(...) or hashlib.pbkdf2_hmac(...), or a
    # library such as argon2 or bcrypt.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A reusable Positive descriptor
# -----------------------------------------------------------------------------
class Positive:
    def __set_name__(self, owner, name):
        # Python calls this ONCE per attribute when the owning class is created:
        # Positive.__set_name__(Order, "quantity"), then (Order, "price").
        # So one descriptor class serves any number of differently named fields.
        self.public_name = name
        self.private_name = "_" + name

    def __get__(self, obj, objtype=None):
        if obj is None:
            # Order.quantity (accessed on the class) -> return the descriptor
            # itself, which is what tools like help() and IDEs expect.
            return self
        return getattr(obj, self.private_name)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.public_name} must be positive, got {value}")
        # Store on the INSTANCE. Storing on self (the descriptor) would make
        # every Order share one value, because there's one descriptor per class.
        setattr(obj, self.private_name, value)


class Order:
    quantity = Positive()
    price = Positive()

    def __init__(self, quantity, price):
        self.quantity = quantity
        self.price = price


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - A cached, invalidated property
# -----------------------------------------------------------------------------
class Dataset:
    def __init__(self, values=None):
        self.values = list(values or [])
        self.computations = 0

    @cached_property
    def stats(self):
        # Runs only on the FIRST access. cached_property then stores the result
        # in self.__dict__["stats"], and later accesses read it straight from
        # there without calling this function at all.
        self.computations += 1
        if not self.values:
            return {"count": 0, "mean": None, "min": None, "max": None}
        return {
            "count": len(self.values),
            "mean": sum(self.values) / len(self.values),
            "min": min(self.values),
            "max": max(self.values),
        }

    def add(self, value):
        self.values.append(value)
        # Invalidate by removing the cached value from the instance dict.
        # pop(..., None) is safe even if stats hasn't been computed yet -
        # `del self.stats` would raise AttributeError in that case.
        self.__dict__.pop("stats", None)

    # PRO VERSION: for values that are cheap to recompute, a plain @property is
    # simpler and can never be stale. Cache only when profiling (Day 49) says so.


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
    print("Day 36 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
