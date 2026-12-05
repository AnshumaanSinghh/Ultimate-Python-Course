"""
Day 33 - Inheritance
====================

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

import json

# =============================================================================
# 1. A BASE CLASS AND A SUBCLASS
# =============================================================================
print("=" * 60)
print("1. Base class and subclass")
print("=" * 60)


class Animal:
    """The BASE class (also called parent or superclass)."""

    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def speak(self):
        return f"{self.name} makes a sound"


# Put the parent class in parentheses to INHERIT from it.
class Cat(Animal):
    """A SUBCLASS (child). It gets everything Animal has, for free."""

    # OVERRIDE: same method name as the parent -> this version wins for cats.
    def speak(self):
        return f"{self.name} says meow"


class Cow(Animal):
    def speak(self):
        return f"{self.name} says moo"


tom = Cat("Tom")          # Cat has no __init__, so Animal's __init__ runs
daisy = Cow("Daisy")
print(tom.eat())          # Tom is eating       <- inherited from Animal
print(tom.speak())        # Tom says meow       <- overridden in Cat
print(daisy.speak())      # Daisy says moo
print(Animal("Generic").speak())   # Generic makes a sound

# NOTE: Python looks for a method on the object's class first, then on its
#       parent, then the grandparent... and uses the first one it finds.


# =============================================================================
# 2. EXTENDING A METHOD WITH super()
# =============================================================================
print()
print("=" * 60)
print("2. Extending with super()")
print("=" * 60)


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        return f"{self.name} earns {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, reports=None):
        # super() gives access to the PARENT's methods.
        # Let Employee do its job (set name and salary)...
        super().__init__(name, salary)
        # ...then add what's special about managers.
        # GOTCHA: never use a mutable default like reports=[] (Day 15)!
        self.reports = reports if reports is not None else []

    def describe(self):
        # EXTEND rather than replace: reuse the parent's text and add to it.
        base = super().describe()
        return f"{base} and manages {len(self.reports)} people"


ana = Employee("Ana", 50_000)
bo = Manager("Bo", 80_000, reports=[ana])
print(ana.describe())     # Ana earns 50000
print(bo.describe())      # Bo earns 80000 and manages 1 people

# GOTCHA: if Manager.__init__ forgot super().__init__(...), bo.name and
#         bo.salary would never be set -> AttributeError later.


# =============================================================================
# 3. CHECKING TYPES: isinstance, issubclass, type
# =============================================================================
print()
print("=" * 60)
print("3. Checking types")
print("=" * 60)

print("isinstance(bo, Manager):", isinstance(bo, Manager))     # True
print("isinstance(bo, Employee):", isinstance(bo, Employee))   # True - a Manager IS an Employee
print("isinstance(ana, Manager):", isinstance(ana, Manager))   # False
print("issubclass(Manager, Employee):", issubclass(Manager, Employee))   # True
print("type(bo) is Employee:", type(bo) is Employee)           # False - type() is EXACT
# PRO TIP: prefer isinstance() - it respects inheritance. type(x) is Y rejects subclasses.

# Every class inherits from `object` in the end:
print("issubclass(Cat, object):", issubclass(Cat, object))     # True
print("Cat.__bases__:", Cat.__bases__)                         # (<class '__main__.Animal'>,)


# =============================================================================
# 4. MULTI-LEVEL INHERITANCE
# =============================================================================
print()
print("=" * 60)
print("4. Multi-level inheritance")
print("=" * 60)


class Mammal(Animal):
    def feed_young(self):
        return f"{self.name} feeds its young with milk"


class Dog(Mammal):                  # Dog -> Mammal -> Animal -> object
    def speak(self):
        return f"{self.name} says woof"


rex = Dog("Rex")
print(rex.speak())        # from Dog
print(rex.feed_young())   # from Mammal
print(rex.eat())          # from Animal
print("Dog MRO:", " -> ".join(cls.__name__ for cls in Dog.__mro__))


# =============================================================================
# 5. MULTIPLE INHERITANCE AND THE MRO
# =============================================================================
print()
print("=" * 60)
print("5. Multiple inheritance and the MRO")
print("=" * 60)


class A:
    def hello(self):
        return "hello from A"


class B(A):
    def hello(self):
        return "hello from B"


class C(A):
    def hello(self):
        return "hello from C"


class D(B, C):        # two parents! B is listed first
    pass


# The Method Resolution Order (MRO) decides which hello() wins.
print("D().hello():", D().hello())                          # hello from B
print("D MRO:", [cls.__name__ for cls in D.__mro__])        # ['D', 'B', 'C', 'A', 'object']
# Rules: children before parents, left-to-right order of bases, each class once.


# =============================================================================
# 6. COOPERATIVE super() - EVERY CLASS RUNS EXACTLY ONCE
# =============================================================================
print()
print("=" * 60)
print("6. Cooperative super()")
print("=" * 60)


class Base:
    def __init__(self, **kwargs):
        print("   Base.__init__")
        super().__init__(**kwargs)     # object.__init__ - end of the chain


class WithName(Base):
    def __init__(self, name, **kwargs):
        print("   WithName.__init__")
        self.name = name               # take the argument we need...
        super().__init__(**kwargs)     # ...and pass the rest along


class WithAge(Base):
    def __init__(self, age, **kwargs):
        print("   WithAge.__init__")
        self.age = age
        super().__init__(**kwargs)


class PersonRecord(WithName, WithAge):
    pass


print("MRO:", [cls.__name__ for cls in PersonRecord.__mro__])
record = PersonRecord(name="Ana", age=30)
print("record:", vars(record))
# NOTE: super() in WithName called WithAge (its SIBLING), not Base!
#       super() means "the NEXT class in the MRO", not "my parent".
#       Thanks to that, Base.__init__ ran only once.


# =============================================================================
# 7. MIXINS
# =============================================================================
print()
print("=" * 60)
print("7. Mixins")
print("=" * 60)


class JsonMixin:
    """Adds one ability: turning the object's attributes into JSON."""

    def to_json(self):
        return json.dumps(vars(self), sort_keys=True)


class ReprMixin:
    """Adds a readable repr built from the object's attributes."""

    def __repr__(self):
        fields = ", ".join(f"{key}={value!r}" for key, value in vars(self).items())
        return f"{type(self).__name__}({fields})"


class Customer(JsonMixin, ReprMixin, Employee):   # mixins first, real base last
    pass


cy = Customer("Cy", 1234)
print("to_json():", cy.to_json())     # {"name": "Cy", "salary": 1234}
print("repr():", repr(cy))            # Customer(name='Cy', salary=1234)


# =============================================================================
# 8. COMPOSITION VS INHERITANCE
# =============================================================================
print()
print("=" * 60)
print("8. Composition vs inheritance")
print("=" * 60)


# Inheritance done WRONG: a stack "is a" list? Then users get ALL list methods.
class BadStack(list):
    def push(self, item):
        self.append(item)


bad = BadStack()
bad.push(1)
bad.push(2)
bad.insert(0, 99)          # GOTCHA: allowed! Breaks the "only touch the top" rule
print("BadStack:", bad)    # [99, 1, 2]


# Composition done RIGHT: a stack HAS a list, and exposes only what it should.
class Stack:
    def __init__(self):
        self._items = []           # the list is an internal detail

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def __len__(self):
        return len(self._items)


good = Stack()
good.push(1)
good.push(2)
print("Stack has insert?", hasattr(good, "insert"))   # False - exactly what we want
print("len(good):", len(good), "| pop():", good.pop())

# NOTE: "is-a" -> inheritance (a Manager IS an Employee).
#       "has-a" -> composition (a Car HAS an Engine, a Stack HAS a list).


# =============================================================================
# 9. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

# PRO TIP: C3 linearization rejects impossible hierarchies at class creation.
try:
    class X:
        pass

    class Y(X):
        pass

    class Z(X, Y):    # X before its own subclass Y? Contradiction!
        pass
except TypeError as error:
    print("TypeError:", error)


# PRO TIP: __init_subclass__ runs every time someone subclasses you - perfect
#          for automatic plugin registries (no metaclass needed).
class Exporter:
    registry = {}

    def __init_subclass__(cls, fmt=None, **kwargs):
        super().__init_subclass__(**kwargs)
        Exporter.registry[fmt or cls.__name__.lower()] = cls


class CsvExporter(Exporter, fmt="csv"):    # class keyword arguments go to __init_subclass__
    pass


class XmlExporter(Exporter):
    pass


print("auto-registered:", sorted(Exporter.registry))   # ['csv', 'xmlexporter']


# PRO TIP: dict subclasses don't route update() through your __setitem__.
from collections import UserDict


class UpperDict(dict):
    def __setitem__(self, key, value):
        super().__setitem__(key.upper(), value)


class UpperUserDict(UserDict):
    def __setitem__(self, key, value):
        super().__setitem__(key.upper(), value)


plain = UpperDict()
plain.update({"a": 1})            # C code bypasses our __setitem__
user = UpperUserDict()
user.update({"a": 1})             # UserDict calls __setitem__ for every key
print("dict subclass:", dict(plain), "| UserDict:", dict(user))   # {'a': 1} | {'A': 1}

# PRO TIP: super() with no arguments works thanks to a hidden __class__ cell
#          the compiler adds to methods that mention super.
print("Manager.describe uses __class__ cell:", "__class__" in Manager.describe.__code__.co_freevars)


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- class Child(Parent): inherits everything; override to change behaviour")
print("- super().method() reuses the parent's version (always in __init__!)")
print("- isinstance() respects inheritance; type() is exact")
print("- The MRO decides lookup order; super() = next class in the MRO")
print("- Mixins add small abilities; prefer composition for 'has-a'")
print("\nNext up: Day 34 - Polymorphism & ABCs.")
