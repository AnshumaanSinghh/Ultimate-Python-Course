"""
Day 37 - Dataclasses & Enums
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

# "dataclasses" and "enum" are both part of the standard library - no installs.
from dataclasses import FrozenInstanceError, asdict, astuple, dataclass, field, fields, replace
from enum import Enum, Flag, IntEnum, auto, unique

# =============================================================================
# 1. THE PROBLEM: CLASSES FULL OF BOILERPLATE
# =============================================================================
print("=" * 60)
print("1. The problem: boilerplate")
print("=" * 60)


# A "plain" class that just holds data needs a lot of repetitive code:
class PlainBook:
    def __init__(self, title, author, pages):
        self.title = title          # we type every field name three times...
        self.author = author
        self.pages = pages

    def __repr__(self):             # ...once more for a readable printout...
        return f"PlainBook(title={self.title!r}, author={self.author!r}, pages={self.pages!r})"

    def __eq__(self, other):        # ...and again so two equal books compare equal.
        if not isinstance(other, PlainBook):
            return NotImplemented
        return (self.title, self.author, self.pages) == (other.title, other.author, other.pages)


print(PlainBook("Dune", "Frank Herbert", 412))
# NOTE: 15 lines just to store three values. Add a field and you must update
#       three places - easy to forget one. Dataclasses fix this.


# =============================================================================
# 2. YOUR FIRST DATACLASS
# =============================================================================
print()
print("=" * 60)
print("2. Your first dataclass")
print("=" * 60)


# @dataclass is a DECORATOR (Day 28). It reads the annotated class variables
# below and WRITES __init__, __repr__ and __eq__ for you.
@dataclass
class Book:
    title: str      # "name: type" is a type annotation - it declares a field
    author: str
    pages: int


dune = Book("Dune", "Frank Herbert", 412)           # positional arguments work...
same = Book(title="Dune", author="Frank Herbert", pages=412)  # ...and so do keywords
print(dune)                    # Book(title='Dune', author='Frank Herbert', pages=412)
print(dune.title)              # fields are normal attributes: Dune
print(dune == same)            # True - compared field by field, not by identity
print(dune is same)            # False - still two different objects in memory

# GOTCHA: annotations are NOT checked at runtime. This "works" even though
#         pages should be an int. Tools like mypy (Day 39) catch it instead.
odd = Book("Odd", "Nobody", "lots")
print(odd)                     # Book(title='Odd', author='Nobody', pages='lots')


# =============================================================================
# 3. DEFAULT VALUES AND field(default_factory=...)
# =============================================================================
print()
print("=" * 60)
print("3. Defaults and default_factory")
print("=" * 60)


@dataclass
class Student:
    name: str                                         # required (no default)
    year: int = 1                                     # optional, defaults to 1
    courses: list[str] = field(default_factory=list)  # a NEW empty list per student


ana = Student("Ana")
ben = Student("Ben", 2)
ana.courses.append("Python")
print(ana)          # Student(name='Ana', year=1, courses=['Python'])
print(ben)          # Student(name='Ben', year=2, courses=[]) - not shared!

# GOTCHA: a plain mutable default would be shared by EVERY instance (the same
#         trap as mutable default arguments on Day 15), so dataclasses refuse it.
try:
    @dataclass
    class BadStudent:
        name: str
        courses: list = []      # not allowed!
except ValueError as error:
    print("ValueError:", error)

# GOTCHA: fields WITHOUT defaults must come before fields WITH defaults,
#         exactly like function parameters.
try:
    @dataclass
    class BadOrder:
        nickname: str = "?"
        name: str               # no default after a default -> error
except TypeError as error:
    print("TypeError:", error)


# =============================================================================
# 4. FROZEN (IMMUTABLE) DATACLASSES
# =============================================================================
print()
print("=" * 60)
print("4. Frozen dataclasses")
print("=" * 60)


@dataclass(frozen=True)        # frozen=True -> fields can't be changed after creation
class Coordinate:
    lat: float
    lon: float


london = Coordinate(51.51, -0.13)
try:
    london.lat = 0.0           # trying to change a frozen field...
except FrozenInstanceError as error:
    print("FrozenInstanceError:", error)

# Frozen dataclasses are HASHABLE, so they can be dict keys or set members.
visited = {london, Coordinate(48.86, 2.35), Coordinate(51.51, -0.13)}
print("Unique places visited:", len(visited))   # 2 - the duplicate London collapsed

# To "change" a frozen object, make a modified COPY with dataclasses.replace().
moved = replace(london, lat=52.0)
print(london, "->", moved)

# NOTE: think of frozen dataclasses as "values" (like numbers or strings):
#       safe to share, safe to use as keys, impossible to change by accident.


# =============================================================================
# 5. ORDERING AND COMPARISON
# =============================================================================
print()
print("=" * 60)
print("5. Ordering with order=True")
print("=" * 60)


# order=True adds <, <=, >, >=. Objects compare like TUPLES of their fields,
# in the order the fields are declared.
@dataclass(order=True)
class Version:
    major: int
    minor: int
    patch: int = 0


releases = [Version(1, 10), Version(1, 2, 5), Version(0, 9, 9), Version(1, 2)]
print(sorted(releases))
print(Version(2, 0) > Version(1, 99))          # True - major is compared first


# field(compare=False) leaves a field out of == and < comparisons.
@dataclass(order=True)
class Player:
    score: int
    name: str = field(compare=False)           # ties are not broken by name


print(Player(10, "Zed") == Player(10, "Amy"))  # True - only score is compared


# =============================================================================
# 6. __post_init__: VALIDATION AND COMPUTED FIELDS
# =============================================================================
print()
print("=" * 60)
print("6. __post_init__")
print("=" * 60)


@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)     # init=False -> NOT a parameter of __init__

    def __post_init__(self):
        # The generated __init__ calls this method right after setting fields.
        # It's the place to VALIDATE input and COMPUTE derived fields.
        if self.width <= 0 or self.height <= 0:
            raise ValueError("width and height must be positive")
        self.area = self.width * self.height


print(Rectangle(3, 4))                    # Rectangle(width=3, height=4, area=12)
try:
    Rectangle(-1, 4)
except ValueError as error:
    print("ValueError:", error)

# GOTCHA: area is calculated ONCE. If you later change width, area is stale.
#         For always-up-to-date values, use a @property (Day 36) instead.


# =============================================================================
# 7. ENUMS: A FIXED SET OF NAMED CONSTANTS
# =============================================================================
print()
print("=" * 60)
print("7. Enum basics")
print("=" * 60)


# An Enum is a set of named, unique choices. Use one whenever a value must be
# ONE OF a known list: days of the week, order status, card suits...
class Weekday(Enum):
    MONDAY = 1
    TUESDAY = 2
    WEDNESDAY = 3
    THURSDAY = 4
    FRIDAY = 5
    SATURDAY = 6
    SUNDAY = 7


today = Weekday.WEDNESDAY
print(today)                      # Weekday.WEDNESDAY
print(today.name, today.value)    # WEDNESDAY 3
print(Weekday(5))                 # look up by VALUE -> Weekday.FRIDAY
print(Weekday["SUNDAY"])          # look up by NAME  -> Weekday.SUNDAY
print([day.name for day in Weekday][:3])  # enums are iterable, in definition order
print(today is Weekday.WEDNESDAY)  # True - each member is a single shared object

# GOTCHA: a plain Enum member is NOT equal to its value.
print(Weekday.MONDAY == 1)        # False! Compare members to members.

# Why bother? Typos become loud errors instead of silent bugs:
try:
    Weekday.FUNDAY
except AttributeError:
    print("Weekday.FUNDAY -> AttributeError (with a plain string, 'funday' would slip through)")


# =============================================================================
# 8. auto() AND METHODS ON ENUMS
# =============================================================================
print()
print("=" * 60)
print("8. auto() and enum methods")
print("=" * 60)


class Status(Enum):
    # auto() picks the values for you (1, 2, 3, ...) when the value itself
    # doesn't matter - only the NAME does.
    TODO = auto()
    IN_PROGRESS = auto()
    DONE = auto()
    CANCELLED = auto()

    # Enums are classes, so they can have methods.
    def is_finished(self):
        return self in (Status.DONE, Status.CANCELLED)


print(Status.IN_PROGRESS.value)            # 2
print(Status.DONE.is_finished())           # True
print(Status.TODO.is_finished())           # False


# =============================================================================
# 9. IntEnum AND Flag
# =============================================================================
print()
print("=" * 60)
print("9. IntEnum and Flag")
print("=" * 60)


# IntEnum members ARE integers, so they compare with numbers and sort naturally.
class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


print(Priority.HIGH > Priority.LOW)        # True
print(Priority.MEDIUM == 2)                # True (unlike a plain Enum)
print(sorted([Priority.HIGH, Priority.LOW, Priority.MEDIUM]))


# Flag members can be COMBINED with | (bitwise OR) - perfect for permissions.
class Permission(Flag):
    READ = auto()       # 1
    WRITE = auto()      # 2
    EXECUTE = auto()    # 4


read_write = Permission.READ | Permission.WRITE
print(read_write)                          # Permission.READ|WRITE (format varies by version)
print(Permission.WRITE in read_write)      # True
print(Permission.EXECUTE in read_write)    # False

# PRO TIP: Python 3.11 added StrEnum (members ARE strings). On 3.10 you get the
#          same effect by mixing in str:   class Color(str, Enum): RED = "red"


# =============================================================================
# 10. PUTTING IT TOGETHER
# =============================================================================
print()
print("=" * 60)
print("10. Dataclasses + enums together")
print("=" * 60)


@dataclass
class Task:
    title: str
    priority: Priority = Priority.MEDIUM   # enums make excellent field types
    status: Status = Status.TODO


tasks = [
    Task("Write report", Priority.HIGH),
    Task("Water plants", Priority.LOW, Status.DONE),
    Task("Reply to emails"),
]
# Sort by priority, highest first, then show only unfinished tasks.
for task in sorted(tasks, key=lambda t: t.priority, reverse=True):
    if not task.status.is_finished():
        print(f"[{task.priority.name:<6}] {task.title} ({task.status.name})")


# =============================================================================
# 11. PRO CORNER
# =============================================================================
# (Beginners: skim this section. It goes beyond what you need today.)
print()
print("=" * 60)
print("11. Pro corner")
print("=" * 60)

import inspect
import sys

# PRO TIP: @dataclass literally generates Python source for __init__ and execs it.
#          inspect shows the signature it built:
print("Generated __init__:", inspect.signature(Rectangle.__init__))

# PRO TIP: slots=True (3.10+) uses __slots__ instead of a per-instance __dict__:
#          less memory, faster attribute access, and typos in assignments fail.
@dataclass(slots=True)
class SlotPoint:
    x: float
    y: float


p = SlotPoint(1.0, 2.0)
print("Has __dict__?", hasattr(p, "__dict__"))       # False
try:
    p.z = 3.0                 # can't add new attributes to a slotted class
except AttributeError as error:
    print("AttributeError:", error)


# PRO TIP: kw_only=True (3.10+) forces keyword arguments - great for classes
#          with many fields, where positional calls become unreadable.
@dataclass(kw_only=True)
class Config:
    host: str = "localhost"
    port: int = 8080
    debug: bool = False


print(Config(port=9000, debug=True))

# PRO TIP: asdict()/astuple() convert recursively (nested dataclasses too) -
#          handy right before json.dumps(). fields() lets you introspect.
print(asdict(Task("Ship it", Priority.HIGH)))
print(astuple(Version(3, 1, 4)))
print([f.name for f in fields(Rectangle)])

# PRO TIP: dataclasses set __match_args__, so they work in match statements (Day 6).
shape = Rectangle(2, 5)
match shape:
    case Rectangle(width=w, height=h) if w == h:
        print("A square!")
    case Rectangle(width, height):
        print(f"A {width}x{height} rectangle")

# PRO TIP: hashing rules. eq=True (default) + frozen=False sets __hash__ = None,
#          because a mutable object's hash could change while it sits in a set.
print("Book hashable?", Book.__hash__ is not None)            # False
print("Coordinate hashable?", Coordinate.__hash__ is not None)  # True


# PRO TIP: @unique turns accidental duplicate values (which create ALIASES) into errors.
try:
    @unique
    class Size(Enum):
        SMALL = 1
        MEDIUM = 2
        LARGE = 2          # oops - would silently become an alias of MEDIUM
except ValueError as error:
    print("ValueError:", error)


# PRO TIP: _missing_ customises failed value lookups, e.g. case-insensitive parsing.
class Env(Enum):
    DEV = "dev"
    PROD = "prod"

    @classmethod
    def _missing_(cls, value):
        if isinstance(value, str):
            for member in cls:
                if member.value == value.lower():
                    return member
        return None        # None -> Python raises the normal ValueError


print(Env("PROD"))         # Env.PROD
print("Size of a Book instance dict:", sys.getsizeof(dune.__dict__), "bytes")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- @dataclass writes __init__, __repr__ and __eq__ from annotated fields")
print("- Use field(default_factory=list) for mutable defaults")
print("- frozen=True makes immutable, hashable value objects; replace() copies")
print("- order=True adds sorting; __post_init__ validates and computes fields")
print("- Enum gives a fixed set of named constants; auto() picks values")
print("- IntEnum compares with ints; Flag members combine with |")
print("\nNext up: Day 38 - Project: Library Management!")
