"""
Day 36 - Encapsulation & Properties
===================================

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

import sys
from functools import cached_property

# =============================================================================
# 1. THE PROBLEM: ANYONE CAN BREAK YOUR OBJECT
# =============================================================================
print("=" * 60)
print("1. Why encapsulation?")
print("=" * 60)


class NaiveAccount:
    def __init__(self, balance):
        self.balance = balance


naive = NaiveAccount(100)
naive.balance = -5000          # nothing stops this!
print("naive balance:", naive.balance)
# ENCAPSULATION = hide the internal data behind methods/properties so the
# object can protect its own rules ("the balance is never negative").


# =============================================================================
# 2. _single_underscore - "INTERNAL, PLEASE DON'T TOUCH"
# =============================================================================
print()
print("=" * 60)
print("2. _protected by convention")
print("=" * 60)


class Account:
    def __init__(self, owner, balance):
        self.owner = owner          # public: part of the interface
        self._balance = balance     # leading underscore = internal detail

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def current_balance(self):
        return self._balance


acc = Account("Ana", 100)
acc.deposit(50)
print("balance via method:", acc.current_balance())    # 150
print("still reachable:", acc._balance)                 # works... but you SHOULDN'T
# NOTE: Python doesn't block access - it trusts you. The underscore is a clear
#       "this may change without warning" sign. ("We're all consenting adults.")


# =============================================================================
# 3. __double_underscore - NAME MANGLING
# =============================================================================
print()
print("=" * 60)
print("3. __private and name mangling")
print("=" * 60)


class Vault:
    def __init__(self, secret):
        self.__secret = secret      # Python renames this to _Vault__secret

    def reveal(self):
        return self.__secret        # inside the class, __secret works normally


vault = Vault("1234")
print("reveal():", vault.reveal())
try:
    print(vault.__secret)
except AttributeError as error:
    print("vault.__secret ->", error)
print("instance dict:", vars(vault))                    # {'_Vault__secret': '1234'}
print("mangled name works:", vault._Vault__secret)      # NOT security!


# The REAL purpose: subclasses can't clash with your attribute by accident.
class Base:
    def __init__(self):
        self.__id = "base-id"       # becomes _Base__id

    def base_id(self):
        return self.__id


class Child(Base):
    def __init__(self):
        super().__init__()
        self.__id = "child-id"      # becomes _Child__id - no clash!


kid = Child()
print("both survive:", vars(kid))
print("Base still sees its own:", kid.base_id())        # base-id


# =============================================================================
# 4. @property - COMPUTED, READ-ONLY AND VALIDATED ATTRIBUTES
# =============================================================================
print()
print("=" * 60)
print("4. @property")
print("=" * 60)


class Circle:
    def __init__(self, radius):
        # This assignment goes THROUGH the setter below, so even the initial
        # value is validated. One rule, enforced everywhere.
        self.radius = radius

    @property
    def radius(self):
        """The GETTER: runs when you READ circle.radius."""
        return self._radius

    @radius.setter
    def radius(self, value):
        """The SETTER: runs when you ASSIGN circle.radius = value."""
        if not isinstance(value, (int, float)):
            raise TypeError("radius must be a number")
        if value <= 0:
            raise ValueError(f"radius must be positive, got {value}")
        # GOTCHA: writing self.radius = value here would call this setter
        #         again -> infinite recursion. Store in _radius instead.
        self._radius = value

    @property
    def area(self):
        """A COMPUTED, READ-ONLY property: always up to date, no setter."""
        return round(3.14159 * self._radius ** 2, 2)

    @property
    def diameter(self):
        return self._radius * 2

    @diameter.setter
    def diameter(self, value):
        self.radius = value / 2     # reuse the radius validation


c = Circle(2)
print("radius:", c.radius, "| area:", c.area)     # no () - looks like an attribute
c.radius = 3
print("after c.radius = 3 -> area:", c.area)      # recomputed automatically
c.diameter = 10
print("after c.diameter = 10 -> radius:", c.radius)

for bad_value in (-1, "big"):
    try:
        c.radius = bad_value
    except (ValueError, TypeError) as error:
        print(f"c.radius = {bad_value!r} -> {type(error).__name__}: {error}")

try:
    c.area = 100
except AttributeError as error:
    print("c.area = 100 -> AttributeError:", error)

try:
    Circle(0)
except ValueError as error:
    print("Circle(0) ->", error)                  # __init__ is protected too


# =============================================================================
# 5. A READ-ONLY BALANCE + THE DELETER
# =============================================================================
print()
print("=" * 60)
print("5. Read-only properties and deleters")
print("=" * 60)


class SafeAccount:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0

    @property
    def balance(self):              # getter only -> read-only from outside
        return self._balance

    def deposit(self, amount):      # the ONLY way to change the balance
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    @property
    def nickname(self):
        return getattr(self, "_nickname", self.owner)

    @nickname.setter
    def nickname(self, value):
        self._nickname = value.strip()

    @nickname.deleter
    def nickname(self):             # runs on: del account.nickname
        del self._nickname


safe = SafeAccount("Bo")
safe.deposit(25)
print("balance:", safe.balance)
try:
    safe.balance = 1_000_000
except AttributeError as error:
    print("safe.balance = ... -> AttributeError:", error)

safe.nickname = "  Bobby "
print("nickname:", repr(safe.nickname))           # 'Bobby' (cleaned by the setter)
del safe.nickname
print("after del, nickname falls back to:", safe.nickname)   # Bo

# NOTE: Python style: start with PLAIN attributes. Switch to a property only
#       when you need validation or computation - callers don't have to change,
#       because obj.x looks the same either way. No Java-style get_x()/set_x().


# =============================================================================
# 6. cached_property - COMPUTE ONCE, REUSE
# =============================================================================
print()
print("=" * 60)
print("6. cached_property")
print("=" * 60)


class Report:
    def __init__(self, numbers):
        self.numbers = list(numbers)
        self.computations = 0

    @cached_property
    def stats(self):
        """Pretend this is slow (e.g. reading a huge file)."""
        self.computations += 1
        mean = sum(self.numbers) / len(self.numbers)
        return {"count": len(self.numbers), "mean": mean, "max": max(self.numbers)}


report = Report([4, 8, 15, 16, 23, 42])
print("first access:", report.stats)
print("second access:", report.stats)
print("computed", report.computations, "time(s)")       # 1
report.numbers.append(100)
del report.stats                    # invalidate the cache after changing the data
print("after invalidating:", report.stats, "| computations:", report.computations)


# =============================================================================
# 7. __slots__ - FIXED ATTRIBUTES, LESS MEMORY
# =============================================================================
print()
print("=" * 60)
print("7. __slots__")
print("=" * 60)


class PointDict:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class PointSlots:
    __slots__ = ("x", "y")          # only these attribute names are allowed

    def __init__(self, x, y):
        self.x = x
        self.y = y


normal, slotted = PointDict(1, 2), PointSlots(1, 2)

normal.z = 3                        # a normal object accepts any new attribute...
try:
    slotted.z = 3                   # ...a slotted one refuses (catches typos!)
except AttributeError as error:
    print("slotted.z = 3 -> AttributeError:", error)

print("normal has __dict__:", hasattr(normal, "__dict__"))     # True
print("slotted has __dict__:", hasattr(slotted, "__dict__"))   # False

# Memory: the normal object ALSO carries a separate dict object.
normal_size = sys.getsizeof(PointDict(1, 2)) + sys.getsizeof(PointDict(1, 2).__dict__)
slotted_size = sys.getsizeof(slotted)
print(f"approx bytes per object: normal={normal_size}, slotted={slotted_size}")
print("slotted is smaller:", slotted_size < normal_size)
# NOTE: exact numbers depend on your Python version - the difference matters
#       when you create millions of objects.


# =============================================================================
# 8. PRO CORNER - DESCRIPTORS
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner - descriptors")
print("=" * 60)


class Positive:
    """A reusable validator: one class instead of many copy-pasted setters."""

    def __set_name__(self, owner, name):
        # Called automatically when the owning class is created.
        self.public_name = name
        self.private_name = "_" + name

    def __get__(self, obj, objtype=None):
        if obj is None:             # accessed on the class: Order.quantity
            return self
        return getattr(obj, self.private_name)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.public_name} must be positive, got {value}")
        setattr(obj, self.private_name, value)


class Order:
    quantity = Positive()           # each descriptor learns its own name
    price = Positive()

    def __init__(self, quantity, price):
        self.quantity = quantity    # -> Positive.__set__
        self.price = price

    @property
    def total(self):
        return self.quantity * self.price


order = Order(3, 9.5)
print("order total:", order.total)
try:
    order.quantity = 0
except ValueError as error:
    print("order.quantity = 0 ->", error)

# PRO TIP: property is a DATA descriptor (it defines __set__), so it beats the
#          instance __dict__ - even if we sneak a value into the dict directly.
c.__dict__["radius"] = "hacked"
print("property wins over __dict__:", c.radius)          # still the real radius

# PRO TIP: cached_property is a NON-data descriptor: after the first access the
#          value sits in the instance __dict__, which then wins.
print("'stats' in report.__dict__:", "stats" in report.__dict__)   # True

# PRO TIP: slots are descriptors too.
print("type(PointSlots.x):", type(PointSlots.x).__name__)          # member_descriptor


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- _name = internal by convention; __name = mangled to _Class__name")
print("- @property gives computed, read-only and validated attributes")
print("- Setters store data in self._name to avoid infinite recursion")
print("- cached_property computes once; __slots__ saves memory and blocks typos")
print("- Under the hood, properties are descriptors")
print("\nNext up: Day 37 - Dataclasses & Enums.")
