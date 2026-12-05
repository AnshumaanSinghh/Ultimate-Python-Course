"""
Day 34 - Polymorphism & ABCs
============================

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

import io
import math
from abc import ABC, abstractmethod
from collections.abc import Iterable, Mapping, Sequence
from functools import singledispatch
from typing import Protocol, runtime_checkable

# =============================================================================
# 1. POLYMORPHISM: SAME CALL, DIFFERENT BEHAVIOUR
# =============================================================================
print("=" * 60)
print("1. Polymorphism")
print("=" * 60)


class Dog:
    def speak(self):
        return "Woof"


class Cat:
    def speak(self):
        return "Meow"


class Duck:
    def speak(self):
        return "Quack"


# ONE line of code, three different behaviours - the object decides.
for animal in [Dog(), Cat(), Duck()]:
    print(f"{type(animal).__name__:>4}: {animal.speak()}")

# NOTE: Without polymorphism we'd need a chain like:
#     if type(animal) == Dog: ...
#     elif type(animal) == Cat: ...
#   ...and EVERY new animal would mean editing that chain everywhere.

# Built-ins are polymorphic too: the same function works on many types.
print("len() on str/list/dict:", len("hello"), len([1, 2, 3]), len({"a": 1}))
print("+ on numbers and strings:", 2 + 3, "|", "py" + "thon")


# =============================================================================
# 2. DUCK TYPING
# =============================================================================
print()
print("=" * 60)
print("2. Duck typing")
print("=" * 60)


class Robot:                      # NOT an animal, no shared parent class...
    def speak(self):              # ...but it has a speak() method
        return "Beep boop"


def chorus(things):
    """Works with ANY object that has .speak() - class doesn't matter."""
    return [thing.speak() for thing in things]


print("chorus:", chorus([Dog(), Robot(), Duck()]))

# A real-world duck: anything with .write() can be used as print()'s file.
buffer = io.StringIO()            # an in-memory "file"
print("written to a StringIO", file=buffer)
print("StringIO captured:", repr(buffer.getvalue()))


# =============================================================================
# 3. EAFP VS LBYL
# =============================================================================
print()
print("=" * 60)
print("3. EAFP vs LBYL")
print("=" * 60)


class Rock:
    pass                          # can't speak


def describe_lbyl(thing):
    # LBYL = "Look Before You Leap": check first.
    if hasattr(thing, "speak"):
        return thing.speak()
    return "(silent)"


def describe_eafp(thing):
    # EAFP = "Easier to Ask Forgiveness than Permission": just try it.
    try:
        speak = thing.speak       # keep the try block SMALL...
    except AttributeError:
        return "(silent)"
    return speak()                # ...so bugs INSIDE speak() aren't hidden


for item in [Dog(), Rock()]:
    print(f"{type(item).__name__}: LBYL={describe_lbyl(item)!r}  EAFP={describe_eafp(item)!r}")
# PRO TIP: EAFP is the idiomatic Python style. It also avoids "time-of-check to
#          time-of-use" races (e.g. a file deleted between exists() and open()).


# =============================================================================
# 4. ABSTRACT BASE CLASSES
# =============================================================================
print()
print("=" * 60)
print("4. Abstract base classes")
print("=" * 60)


class Shape(ABC):                   # inherit from ABC to enable abstract methods
    @abstractmethod
    def area(self):
        """Every shape MUST implement this."""

    @abstractmethod
    def perimeter(self):
        """...and this."""

    # A CONCRETE method: shared by all shapes, built on the abstract ones.
    def describe(self):
        return f"{type(self).__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


for shape in [Circle(1), Rectangle(3, 4)]:
    print(shape.describe())

# You can't create the abstract class itself...
try:
    Shape()
except TypeError as error:
    print("Shape() ->", error)


# ...nor a subclass that forgot an abstract method.
class Triangle(Shape):
    def area(self):
        return 0.0                  # forgot perimeter()!


try:
    Triangle()
except TypeError as error:
    print("Triangle() ->", error)
# NOTE: The mistake is caught when the object is CREATED - not days later when
#       someone finally calls triangle.perimeter() in production.


# =============================================================================
# 5. collections.abc - INTERFACES WITH FREE METHODS
# =============================================================================
print()
print("=" * 60)
print("5. collections.abc")
print("=" * 60)


class Playlist(Sequence):
    """Implement just __getitem__ and __len__; Sequence adds the rest."""

    def __init__(self, songs):
        self._songs = list(songs)

    def __getitem__(self, index):
        return self._songs[index]

    def __len__(self):
        return len(self._songs)


playlist = Playlist(["Intro", "Hit Song", "Ballad", "Hit Song"])
print("len:", len(playlist))
print("'Ballad' in playlist:", "Ballad" in playlist)          # __contains__ - free
print("count('Hit Song'):", playlist.count("Hit Song"))       # free
print("index('Ballad'):", playlist.index("Ballad"))           # free
print("reversed:", list(reversed(playlist)))                  # __reversed__ - free
print("for-loop works:", [song.upper() for song in playlist]) # __iter__ - free

# The ABCs are also great for type checks that accept MANY types:
print("isinstance(playlist, Sequence):", isinstance(playlist, Sequence))  # True
print("isinstance((1, 2), Sequence):", isinstance((1, 2), Sequence))      # True
print("isinstance({}, Mapping):", isinstance({}, Mapping))                # True
print("isinstance(5, Iterable):", isinstance(5, Iterable))                # False


# =============================================================================
# 6. typing.Protocol - DUCK TYPING FOR TYPE CHECKERS (PREVIEW)
# =============================================================================
print()
print("=" * 60)
print("6. Protocols (preview of Day 39)")
print("=" * 60)


@runtime_checkable          # lets isinstance() work with the protocol
class Speaker(Protocol):
    def speak(self) -> str: ...


def announce(thing: Speaker) -> str:      # "any object with speak() -> str"
    return thing.speak().upper() + "!"


print(announce(Robot()))                               # BEEP BOOP!
print("Robot is a Speaker:", isinstance(Robot(), Speaker))   # True - no inheritance!
print("Rock is a Speaker:", isinstance(Rock(), Speaker))     # False
# NOTE: The `-> str` and `: Speaker` parts are TYPE HINTS (Day 39). Python
#       ignores them at runtime; tools like mypy use them to catch bugs.


# =============================================================================
# 7. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("7. Pro corner")
print("=" * 60)

# PRO TIP: ABCMeta records abstract methods in a frozenset:
print("Shape.__abstractmethods__:", sorted(Shape.__abstractmethods__))
print("Circle.__abstractmethods__:", sorted(Circle.__abstractmethods__))   # [] -> instantiable


# PRO TIP: virtual subclasses - register() without inheriting.
class Drawable(ABC):
    @abstractmethod
    def draw(self):
        ...


class LegacyWidget:                # third-party class we can't change
    def draw(self):
        return "drawing legacy widget"


Drawable.register(LegacyWidget)
print("LegacyWidget is Drawable:", isinstance(LegacyWidget(), Drawable))   # True
print("...but not in its MRO:", Drawable in LegacyWidget.__mro__)           # False


# PRO TIP: __subclasshook__ = structural check, like collections.abc.Iterable.
class Closeable(ABC):
    @classmethod
    def __subclasshook__(cls, C):
        if cls is Closeable:
            if any("close" in klass.__dict__ for klass in C.__mro__):
                return True
        return NotImplemented      # fall back to normal inheritance rules


print("StringIO is Closeable:", isinstance(io.StringIO(), Closeable))   # True
print("Dog is Closeable:", isinstance(Dog(), Closeable))                # False


# PRO TIP: singledispatch - polymorphism on the type of the FIRST ARGUMENT,
#          even for built-in types you don't own.
@singledispatch
def to_text(value):
    return f"<{type(value).__name__}>"


@to_text.register
def _(value: int):
    return f"int with {len(str(abs(value)))} digit(s)"


@to_text.register
def _(value: list):
    return f"list of {len(value)}: " + ", ".join(to_text(item) for item in value)


print("to_text(12345):", to_text(12345))
print("to_text([1, 'a', 2.5]):", to_text([1, "a", 2.5]))
print("bool dispatches as int:", to_text(True))   # GOTCHA: bool is a subclass of int!


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Polymorphism: one interface (method name), many implementations")
print("- Duck typing: Python cares what an object CAN DO, not what it IS")
print("- EAFP (try/except) is more Pythonic than type checks")
print("- ABCs + @abstractmethod enforce an interface at creation time")
print("- collections.abc gives free methods; Protocols add static checking")
print("\nNext up: Day 35 - Magic Methods.")
