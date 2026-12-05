"""
Day 35 - Magic Methods
======================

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

import math
from functools import total_ordering

# =============================================================================
# 1. WHAT ARE MAGIC METHODS?
# =============================================================================
print("=" * 60)
print("1. Magic methods are called FOR you")
print("=" * 60)

# Built-in syntax is secretly a method call. These pairs do the same thing:
numbers = [3, 1, 2]
print(len(numbers), "==", numbers.__len__())          # 3 == 3
print(2 + 3, "==", (2).__add__(3))                    # 5 == 5
print("a" in "cat", "==", "cat".__contains__("a"))    # True == True
print(numbers[0], "==", numbers.__getitem__(0))       # 3 == 3
# NOTE: "dunder" = Double UNDERscore. You almost never CALL dunder methods
#       yourself - you DEFINE them, and Python calls them when you use
#       len(), +, ==, [], for, print() ... on your objects.


# =============================================================================
# 2. __repr__ VS __str__
# =============================================================================
print()
print("=" * 60)
print("2. __repr__ vs __str__")
print("=" * 60)


class PlainBook:
    def __init__(self, title):
        self.title = title


print("Without dunders:", "<__main__.PlainBook object at 0x...>")   # not helpful!


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __repr__(self):
        # For DEVELOPERS: unambiguous, ideally valid Python to recreate the object.
        # !r inside an f-string uses repr(), which adds quotes around strings.
        return f"Book({self.title!r}, {self.author!r})"

    def __str__(self):
        # For USERS: friendly and readable.
        return f"{self.title} by {self.author}"


dune = Book("Dune", "Frank Herbert")
print("print(dune):  ", dune)            # uses __str__
print("repr(dune):   ", repr(dune))      # uses __repr__
print("in a list:    ", [dune])          # GOTCHA: containers show items with __repr__
print("f-string !r:  ", f"{dune!r}")
# PRO TIP: if you only write ONE, write __repr__ - str() falls back to it.


# =============================================================================
# 3. EQUALITY AND ORDERING
# =============================================================================
print()
print("=" * 60)
print("3. Equality and ordering")
print("=" * 60)

# By default, == compares IDENTITY (same object?), not contents:
print("PlainBook('x') == PlainBook('x'):", PlainBook("x") == PlainBook("x"))   # False


@total_ordering        # given __eq__ and __lt__, it writes <=, > and >= for us
class Version:
    def __init__(self, text):
        self.text = text
        # "1.10.2" -> (1, 10, 2). Tuples compare item by item, left to right.
        self.parts = tuple(int(part) for part in text.split("."))

    def __repr__(self):
        return f"Version({self.text!r})"

    def __eq__(self, other):
        if not isinstance(other, Version):
            # NotImplemented = "I don't know how to compare with that".
            # Python then tries the OTHER object's __eq__, then falls back.
            return NotImplemented
        return self.parts == other.parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented
        return self.parts < other.parts

    def __hash__(self):
        # Equal objects MUST have equal hashes -> hash the same data __eq__ uses.
        return hash(self.parts)


versions = [Version("1.10.0"), Version("1.2.0"), Version("1.9.3")]
print("sorted:", sorted(versions))      # numeric order, not text order!
print("as text it would be:", sorted(v.text for v in versions))   # '1.10.0' < '1.2.0' (wrong)
print("1.2.0 == 1.2.0:", Version("1.2.0") == Version("1.2.0"))    # True
print("1.2 >= 1.10 (from total_ordering):", Version("1.2") >= Version("1.10"))   # False
print("max():", max(versions))
print("Version == 'abc':", Version("1.0") == "abc")               # False - via NotImplemented
try:
    Version("1.0") < "abc"
except TypeError as error:
    print("Version < 'abc' -> TypeError:", error)


# =============================================================================
# 4. __hash__: USING OBJECTS IN SETS AND AS DICT KEYS
# =============================================================================
print()
print("=" * 60)
print("4. __eq__ and __hash__")
print("=" * 60)

unique = {Version("2.0"), Version("2.0"), Version("2.1")}
print("set of versions:", sorted(unique))      # duplicates removed: 2 items


class OnlyEq:
    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        return isinstance(other, OnlyEq) and self.value == other.value


print("OnlyEq.__hash__ is None:", OnlyEq.__hash__ is None)   # Python removed the hash!
try:
    {OnlyEq(1)}
except TypeError as error:
    print("{OnlyEq(1)} -> TypeError:", error)
# GOTCHA: defining __eq__ without __hash__ makes objects unhashable. Only add a
#         __hash__ if the fields used by __eq__ never change after creation.


# =============================================================================
# 5. ARITHMETIC OPERATORS (+ REFLECTED VERSIONS)
# =============================================================================
print()
print("=" * 60)
print("5. Arithmetic operators")
print("=" * 60)


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __add__(self, other):                     # self + other
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)   # a NEW object

    def __radd__(self, other):                    # other + self, when other can't
        if other == 0:                            # lets sum() start from 0
            return self
        return NotImplemented

    def __sub__(self, other):                     # self - other
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):                    # self * 3
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector(self.x * scalar, self.y * scalar)

    __rmul__ = __mul__                            # 3 * self -> same result

    def __neg__(self):                            # -self
        return Vector(-self.x, -self.y)

    def __abs__(self):                            # abs(self) = length
        return math.hypot(self.x, self.y)


a, b = Vector(1, 2), Vector(3, 4)
print("a + b =", a + b)              # Vector(4, 6)
print("b - a =", b - a)              # Vector(2, 2)
print("a * 3 =", a * 3)              # Vector(3, 6)
print("3 * a =", 3 * a)              # Vector(3, 6) - int can't, so __rmul__ runs
print("-a =", -a)                    # Vector(-1, -2)
print("abs(b) =", abs(b))            # 5.0
print("sum([a, b, a]) =", sum([a, b, a]))   # Vector(5, 8) - needs __radd__ for 0 + a
print("a unchanged:", a)             # operators return NEW objects

a_copy = a
a_copy += b                          # no __iadd__, so this is a_copy = a_copy + b
print("after a_copy += b: a =", a, "| a_copy =", a_copy)   # a is untouched
try:
    a + 5
except TypeError as error:
    print("a + 5 -> TypeError:", error)


# =============================================================================
# 6. CONTAINERS AND ITERATION
# =============================================================================
print()
print("=" * 60)
print("6. Containers and iteration")
print("=" * 60)


class Playlist:
    def __init__(self, name, songs=None):
        self.name = name
        self._songs = list(songs or [])

    def __repr__(self):
        return f"Playlist({self.name!r}, {self._songs!r})"

    def __len__(self):                    # len(playlist)
        return len(self._songs)

    def __getitem__(self, index):         # playlist[0], playlist[-1], playlist[1:3]
        result = self._songs[index]
        if isinstance(index, slice):      # a slice gives back a new Playlist
            return Playlist(f"{self.name} (part)", result)
        return result

    def __setitem__(self, index, song):   # playlist[0] = "New song"
        self._songs[index] = song

    def __contains__(self, song):         # "x" in playlist
        return song in self._songs

    def __iter__(self):                   # for song in playlist
        # A generator (Day 27): each loop gets a FRESH iterator.
        for song in self._songs:
            yield song


road_trip = Playlist("Road trip", ["Intro", "Highway", "Sunset", "Outro"])
print("len:", len(road_trip))
print("[0] / [-1]:", road_trip[0], "/", road_trip[-1])
print("[1:3]:", road_trip[1:3])
print("'Sunset' in:", "Sunset" in road_trip)
road_trip[0] = "Overture"
print("loop:", [song.upper() for song in road_trip])
print("loop again works:", list(road_trip) == list(road_trip))


# =============================================================================
# 7. TRUTHINESS (__bool__) AND CALLABLE OBJECTS (__call__)
# =============================================================================
print()
print("=" * 60)
print("7. __bool__ and __call__")
print("=" * 60)

empty = Playlist("Empty")
# No __bool__? Python uses __len__: length 0 means False.
print("bool(empty):", bool(empty), "| bool(road_trip):", bool(road_trip))
if not empty:
    print("The empty playlist is falsy, like an empty list.")


class Account:
    def __init__(self, balance):
        self.balance = balance

    def __bool__(self):                   # explicit truthiness rule
        return self.balance > 0


print("bool(Account(0)):", bool(Account(0)), "| bool(Account(10)):", bool(Account(10)))


class Multiplier:
    """An object you can CALL like a function - but it remembers its factor."""

    def __init__(self, factor):
        self.factor = factor
        self.calls = 0

    def __call__(self, value):            # multiplier(value)
        self.calls += 1
        return value * self.factor


triple = Multiplier(3)
print("triple(7):", triple(7))                          # 21
print("map with it:", list(map(triple, [1, 2, 3])))     # [3, 6, 9]
print("calls so far:", triple.calls)                    # 4 - state is remembered
print("callable(triple):", callable(triple))            # True


# =============================================================================
# 8. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

# PRO TIP: special methods are looked up on the TYPE, not the instance.
weird = Playlist("weird", ["a"])
weird.__len__ = lambda: 999               # stored in the instance __dict__...
print("len(weird):", len(weird), "| weird.__len__():", weird.__len__())   # 1 | 999


# PRO TIP: __format__ lets your objects understand format specs.
class Money:
    def __init__(self, amount, currency="USD"):
        self.amount = amount
        self.currency = currency

    def __format__(self, spec):
        # Use the spec for the number, then add the currency.
        return f"{format(self.amount, spec or ',.2f')} {self.currency}"


price = Money(1234.5)
print(f"default: {price}  |  no decimals: {price:,.0f}")


# PRO TIP: a subclass's reflected method is tried FIRST, so subclasses can
#          take control of mixed operations.
class Base:
    def __add__(self, other):
        return "Base.__add__"


class Child(Base):
    def __radd__(self, other):
        return "Child.__radd__"


print("Base() + Child() ->", Base() + Child())          # Child.__radd__


# PRO TIP: __getattr__ runs only when normal lookup FAILS -> easy delegation.
class LoggedList:
    def __init__(self):
        self._data = []
        self.log = []

    def __getattr__(self, name):
        self.log.append(name)
        return getattr(self._data, name)  # forward everything else to the list


logged = LoggedList()
logged.append(1)
logged.append(2)
print("delegated:", logged._data, "| log:", logged.log)


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Dunder methods let your objects work with Python's syntax")
print("- __repr__ for developers, __str__ for users (write __repr__ first)")
print("- Return NotImplemented for types you can't handle")
print("- __eq__ and __hash__ must agree; @total_ordering fills in comparisons")
print("- __add__/__radd__, __len__/__getitem__/__iter__, __bool__, __call__")
print("\nNext up: Day 36 - Encapsulation & Properties.")
