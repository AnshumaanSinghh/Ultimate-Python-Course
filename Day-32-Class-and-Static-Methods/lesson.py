"""
Day 32 - Class & Static Methods
===============================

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

# =============================================================================
# 1. CLASS ATTRIBUTES VS INSTANCE ATTRIBUTES
# =============================================================================
print("=" * 60)
print("1. Class attributes vs instance attributes")
print("=" * 60)


class Pizza:
    # A CLASS ATTRIBUTE: written in the class body, outside any method.
    # There is ONE copy, stored on the class, shared by every pizza.
    restaurant = "Mario's"
    MAX_TOPPINGS = 5          # constants are a classic use of class attributes

    def __init__(self, size):
        # An INSTANCE ATTRIBUTE: stored on self, one copy per object.
        self.size = size


small = Pizza("small")
large = Pizza("large")
print(small.size, "|", large.size)               # small | large  (different)
print(small.restaurant, "|", large.restaurant)   # Mario's | Mario's (shared)
print("Read it from the class too:", Pizza.restaurant)

# Changing the class attribute ON THE CLASS is seen by every instance:
Pizza.restaurant = "Luigi's"
print("After renaming on the class:", small.restaurant, "|", large.restaurant)


# =============================================================================
# 2. LOOKUP ORDER AND SHADOWING
# =============================================================================
print()
print("=" * 60)
print("2. Lookup order and shadowing")
print("=" * 60)

# Reading small.restaurant: Python looks in the INSTANCE first, then the CLASS.
print("'restaurant' in small.__dict__?", "restaurant" in small.__dict__)  # False
print("'restaurant' in Pizza.__dict__?", "restaurant" in Pizza.__dict__)  # True

# ASSIGNING through an instance always creates an INSTANCE attribute...
small.restaurant = "Home made"
# ...which hides ("shadows") the class attribute - for this object only.
print("small:", small.restaurant)    # Home made
print("large:", large.restaurant)    # Luigi's
print("Pizza:", Pizza.restaurant)    # Luigi's

# Deleting the instance attribute makes the class attribute visible again.
del small.restaurant
print("after del, small:", small.restaurant)   # Luigi's


# =============================================================================
# 3. THE MUTABLE CLASS ATTRIBUTE TRAP
# =============================================================================
print()
print("=" * 60)
print("3. The mutable class attribute trap")
print("=" * 60)


class BuggyTeam:
    members = []                      # GOTCHA: ONE list, shared by ALL teams

    def add(self, name):
        self.members.append(name)     # finds the CLASS list and changes it


red = BuggyTeam()
blue = BuggyTeam()
red.add("Ana")
print("blue.members (buggy):", blue.members)   # ['Ana']  <- blue never added anyone!
# Why? .append() doesn't ASSIGN to self.members - it MUTATES the list it finds,
# and the list it finds is the one on the class.


class Team:
    def __init__(self):
        self.members = []             # FIX: a NEW list for each team

    def add(self, name):
        self.members.append(name)


red, blue = Team(), Team()
red.add("Ana")
print("blue.members (fixed):", blue.members)   # []


# =============================================================================
# 4. A SHARED COUNTER (AND ANOTHER TRAP)
# =============================================================================
print()
print("=" * 60)
print("4. A shared counter")
print("=" * 60)


class Robot:
    population = 0                    # how many robots exist (shared)

    def __init__(self, name):
        self.name = name
        # Update the shared counter THROUGH THE CLASS.
        Robot.population += 1
        # GOTCHA: self.population += 1 would create an INSTANCE attribute
        #         (self.population = self.population + 1) and the class
        #         counter would stay at 0.

    # @classmethod: the method receives the CLASS as its first argument (cls)
    # instead of an instance. No object is needed to call it.
    @classmethod
    def how_many(cls):
        return f"There are {cls.population} robots."


print(Robot.how_many())       # There are 0 robots.   <- called on the class
r2 = Robot("R2")
c3 = Robot("C3")
print(Robot.how_many())       # There are 2 robots.
print(r2.how_many())          # also works on an instance - cls is still Robot


# =============================================================================
# 5. ALTERNATIVE CONSTRUCTORS WITH @classmethod
# =============================================================================
print()
print("=" * 60)
print("5. Alternative constructors")
print("=" * 60)


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):
        """Build a Person from text like 'Ana, 30'."""
        name, age = text.split(",")
        # cls(...) calls the class -> runs __init__ -> returns a new instance.
        return cls(name.strip(), int(age))

    @classmethod
    def from_dict(cls, data):
        """Build a Person from a dict like {'name': 'Bo', 'age': 25}."""
        return cls(data["name"], data["age"])

    @classmethod
    def from_birth_year(cls, name, birth_year, current_year):
        return cls(name, current_year - birth_year)

    def describe(self):
        return f"{self.name} ({self.age})"


people = [
    Person("Cy", 41),                                   # the normal way
    Person.from_string("Ana, 30"),                      # from text (e.g. a CSV line)
    Person.from_dict({"name": "Bo", "age": 25}),        # from JSON data
    Person.from_birth_year("Di", 1990, 2026),           # from different information
]
for person in people:
    print(" -", person.describe())

# NOTE: Named constructors are much clearer than one __init__ full of flags
#       like Person(text=None, data=None, birth_year=None, ...).
# PRO TIP: the standard library is full of them:
from datetime import date

print("date.fromisoformat:", date.fromisoformat("2026-12-02"))
print("dict.fromkeys:", dict.fromkeys(["a", "b"], 0))
print("int.from_bytes:", int.from_bytes(b"\x01\x00", "big"))   # 256


# =============================================================================
# 6. @staticmethod - HELPERS THAT LIVE IN THE CLASS
# =============================================================================
print()
print("=" * 60)
print("6. Static methods")
print("=" * 60)


class Temperature:
    # A static method gets NO automatic first argument - no self, no cls.
    # It's a normal function that lives in the class because it belongs there.
    @staticmethod
    def c_to_f(celsius):
        return celsius * 9 / 5 + 32

    @staticmethod
    def f_to_c(fahrenheit):
        return (fahrenheit - 32) * 5 / 9

    @staticmethod
    def is_valid_celsius(value):
        return value >= -273.15        # nothing can be colder than absolute zero


print("100 C ->", Temperature.c_to_f(100), "F")       # 212.0
print("32 F ->", Temperature.f_to_c(32), "C")         # 0.0
print("-300 C valid?", Temperature.is_valid_celsius(-300))   # False
print("Called via an instance:", Temperature().c_to_f(0))    # 32.0


# =============================================================================
# 7. ALL THREE TOGETHER
# =============================================================================
print()
print("=" * 60)
print("7. Instance vs class vs static methods")
print("=" * 60)


class Circle:
    PI = 3.14159                                  # class attribute

    def __init__(self, radius):
        if not Circle.is_valid_radius(radius):    # static helper used for validation
            raise ValueError("radius must be positive")
        self.radius = radius

    def area(self):                               # INSTANCE method: needs this circle's radius
        return round(self.PI * self.radius ** 2, 2)

    @classmethod
    def from_diameter(cls, diameter):             # CLASS method: another way to build one
        return cls(diameter / 2)

    @staticmethod
    def is_valid_radius(value):                   # STATIC method: needs only its argument
        return value > 0


print("Circle(2).area():", Circle(2).area())                  # 12.57
print("Circle.from_diameter(10).radius:", Circle.from_diameter(10).radius)   # 5.0
print("Circle.is_valid_radius(-1):", Circle.is_valid_radius(-1))             # False
try:
    Circle(-5)
except ValueError as error:
    print("Circle(-5) ->", error)


# =============================================================================
# 8. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

# PRO TIP: classmethod and staticmethod are DESCRIPTORS. Look at the raw objects
#          stored in the class dict, then at what attribute access gives you:
print("raw:", type(Circle.__dict__["from_diameter"]).__name__,
      "| accessed:", type(Circle.from_diameter).__name__)          # classmethod | method
print("raw:", type(Circle.__dict__["is_valid_radius"]).__name__,
      "| accessed:", type(Circle.is_valid_radius).__name__)        # staticmethod | function
print("bound to the class:", Circle.from_diameter.__self__ is Circle)   # True


# PRO TIP: because cls is "whatever class it was called on", alternative
#          constructors work for subclasses automatically. (Inheritance is
#          tomorrow's topic - for now just notice the class name printed.)
class Employee(Person):
    pass


emp = Employee.from_string("Eve, 28")
print("Employee.from_string returned type:", type(emp).__name__)   # Employee, not Person


# PRO TIP: a registry - a class-level dict filled by a decorator classmethod.
#          (Decorators were Day 28.) Frameworks register routes/commands this way.
class Converter:
    _registry = {}                                 # shared on purpose this time!

    @classmethod
    def register(cls, name):
        def decorator(func):
            cls._registry[name] = func
            return func
        return decorator

    @classmethod
    def convert(cls, name, value):
        if name not in cls._registry:
            raise KeyError(f"unknown conversion {name!r}; known: {sorted(cls._registry)}")
        return cls._registry[name](value)


@Converter.register("km_to_miles")
def km_to_miles(km):
    return round(km * 0.621371, 3)


@Converter.register("kg_to_lb")
def kg_to_lb(kg):
    return round(kg * 2.204623, 3)


print("convert km_to_miles 10:", Converter.convert("km_to_miles", 10))   # 6.214
print("registered:", sorted(Converter._registry))

# PRO TIP: inside a method, type(self).attr reaches the class of THIS object,
#          which respects subclasses - better than hard-coding the class name.


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Class attributes are shared; instance attributes belong to one object")
print("- Assigning on an instance shadows the class attribute")
print("- Never use a mutable class attribute for per-object data")
print("- @classmethod gets cls: great for counters and alternative constructors")
print("- @staticmethod gets nothing: a helper function grouped with the class")
print("\nNext up: Day 33 - Inheritance.")
