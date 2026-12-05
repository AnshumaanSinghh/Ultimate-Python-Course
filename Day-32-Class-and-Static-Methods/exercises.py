"""
Day 32 - Exercises
==================

How to work through this file
-----------------------------
1. Replace every `pass  # TODO: write your code here` with real code.
   Remember the decorators: @classmethod / @staticmethod are already written
   for you where needed - don't remove them!
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import math


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Employee with a shared raise percentage
# -----------------------------------------------------------------------------
class Employee:
    """An employee. All employees share the class attributes below.

    - __init__(name, salary) stores both as instance attributes.
    - apply_raise() multiplies the salary by (1 + raise_percent), rounds it to
      2 decimals, stores it and returns it. Read raise_percent through self,
      so a single employee CAN be given a special percentage.

    >>> e = Employee("Ana", 1000)
    >>> e.company, e.apply_raise()
    ('PyCorp', 1050.0)
    """

    company = "PyCorp"
    raise_percent = 0.05

    def __init__(self, name, salary):
        pass  # TODO: write your code here

    def apply_raise(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Robot population counter
# -----------------------------------------------------------------------------
class Robot:
    """Every new Robot adds 1 to the shared `population`; destroy() removes 1.

    >>> Robot.population = 0
    >>> r1, r2 = Robot("R1"), Robot("R2")
    >>> Robot.how_many()
    2
    >>> r1.destroy(); Robot.how_many()
    1
    """

    population = 0

    def __init__(self, name):
        pass  # TODO: store the name and update the CLASS counter

    def destroy(self):
        pass  # TODO: write your code here

    @classmethod
    def how_many(cls):
        """Return the current population (an int)."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Temperature static converters
# -----------------------------------------------------------------------------
class Temperature:
    """Static helper methods. Round results to 2 decimals.

    >>> Temperature.c_to_f(100), Temperature.f_to_c(212), Temperature.is_freezing(-1)
    (212.0, 100.0, True)
    """

    @staticmethod
    def c_to_f(celsius):
        pass  # TODO: F = C * 9/5 + 32

    @staticmethod
    def f_to_c(fahrenheit):
        pass  # TODO: C = (F - 32) * 5/9

    @staticmethod
    def is_freezing(celsius):
        """True if the temperature is at or below 0 C."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Person alternative constructors
# -----------------------------------------------------------------------------
class Person:
    """A person with a name and an age.

    - from_string("Ana, 30")  -> Person("Ana", 30)   (strip spaces, age is an int)
    - from_birth_year("Bo", 1990, 2026) -> Person("Bo", 36)
    Both must return cls(...), not Person(...).
    """

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):
        pass  # TODO: write your code here

    @classmethod
    def from_birth_year(cls, name, birth_year, current_year):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Pizza factory methods
# -----------------------------------------------------------------------------
class Pizza:
    """A pizza is a list of ingredients.

    - margherita() returns a NEW Pizza with ["mozzarella", "tomatoes"]
    - pepperoni()  returns a NEW Pizza with ["mozzarella", "tomatoes", "pepperoni"]
    Each call must create a fresh list: adding an ingredient to one margherita
    must not change the next margherita.
    """

    def __init__(self, ingredients):
        self.ingredients = ingredients

    @classmethod
    def margherita(cls):
        pass  # TODO: write your code here

    @classmethod
    def pepperoni(cls):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Fix the shared-list bug
# This class has a bug: every Team shares the SAME members list.
# Fix it so each Team has its own list. Keep add_member() working.
# -----------------------------------------------------------------------------
class Team:
    members = []

    def __init__(self, name):
        self.name = name

    def add_member(self, person):
        self.members.append(person)


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A Converter registry
# -----------------------------------------------------------------------------
class Converter:
    """Unit converters register themselves with a decorator.

        @Converter.register("km_to_miles")
        def km_to_miles(km):
            return km * 0.621371

    - register(name): returns a decorator that stores the function in
      cls._registry under `name` and returns the ORIGINAL function unchanged.
    - convert(name, value): call the registered function; raise KeyError for
      an unknown name.
    - available(): sorted list of registered names.
    """

    _registry = {}

    @classmethod
    def register(cls, name):
        pass  # TODO: write your code here (hint: define and return an inner function)

    @classmethod
    def convert(cls, name, value):
        pass  # TODO: write your code here

    @classmethod
    def available(cls):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Subclass-friendly constructors
# -----------------------------------------------------------------------------
class Point:
    """A 2-D point.

    - from_tuple((x, y)) -> a new point (use cls!)
    - origin()           -> a new point at (0, 0)
    - distance(a, b)     -> straight-line distance between two points (static)

    If someone writes `class LabeledPoint(Point): pass`, then
    LabeledPoint.from_tuple((1, 2)) must return a LabeledPoint, not a Point.
    """

    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def from_tuple(cls, pair):
        pass  # TODO: write your code here

    @classmethod
    def origin(cls):
        pass  # TODO: write your code here

    @staticmethod
    def distance(a, b):
        pass  # TODO: write your code here (hint: math.hypot)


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
    ana, bo = Employee("Ana", 1000), Employee("Bo", 2000)
    assert getattr(ana, "salary", None) == 1000, "Employee('Ana', 1000).salary should be 1000"
    assert ana.apply_raise() == 1050.0, "apply_raise() at 5% on 1000 should return 1050.0"
    assert ana.salary == 1050.0, "apply_raise() should also store the new salary"
    bo.raise_percent = 0.10                      # a special raise for Bo only
    assert bo.apply_raise() == 2200.0, "Bo's own raise_percent (10%) should be used"
    assert Employee.raise_percent == 0.05, "the class attribute must stay 0.05"
    assert ana.company == bo.company == "PyCorp", "company is shared"


def _test_ex2():
    Robot.population = 0
    r1, r2 = Robot("R1"), Robot("R2")
    assert Robot.how_many() == 2, f"after creating 2 robots, how_many() should be 2, got {Robot.how_many()!r}"
    assert getattr(r1, "name", None) == "R1", "store the robot's name on self"
    r1.destroy()
    assert Robot.how_many() == 1, "after destroy(), how_many() should be 1"
    assert "population" not in vars(r2), "update Robot.population, not self.population"


def _test_ex3():
    assert Temperature.c_to_f(100) == 212.0, "c_to_f(100) should be 212.0"
    assert Temperature.f_to_c(212) == 100.0, "f_to_c(212) should be 100.0"
    assert Temperature.f_to_c(100) == 37.78, "f_to_c(100) should be rounded to 37.78"
    assert Temperature.is_freezing(0) is True, "is_freezing(0) should be True"
    assert Temperature.is_freezing(5) is False, "is_freezing(5) should be False"


def _test_ex4():
    ana = Person.from_string("Ana, 30")
    assert isinstance(ana, Person), "from_string should return a Person"
    assert (ana.name, ana.age) == ("Ana", 30), f"expected ('Ana', 30), got {(ana.name, ana.age)!r}"
    bo = Person.from_birth_year("Bo", 1990, 2026)
    assert isinstance(bo, Person) and (bo.name, bo.age) == ("Bo", 36), "from_birth_year('Bo', 1990, 2026) -> Bo, 36"

    class Student(Person):
        pass

    assert type(Student.from_string("Cy, 20")) is Student, "use cls(...) so subclasses get their own type"


def _test_ex5():
    m1 = Pizza.margherita()
    assert isinstance(m1, Pizza), "margherita() should return a Pizza"
    assert m1.ingredients == ["mozzarella", "tomatoes"], f"wrong margherita: {m1.ingredients!r}"
    assert Pizza.pepperoni().ingredients == ["mozzarella", "tomatoes", "pepperoni"], "wrong pepperoni"
    m1.ingredients.append("basil")
    assert Pizza.margherita().ingredients == ["mozzarella", "tomatoes"], "each call must build a fresh list"


def _test_ex6():
    red, blue = Team("red"), Team("blue")
    red.add_member("Ana")
    assert red.members == ["Ana"], "red.members should be ['Ana']"
    assert blue.members == [], f"blue.members should be [] but got {blue.members!r} - the list is shared!"


def _test_ex7():
    Converter._registry = {}

    @Converter.register("double")
    def double(value):
        return value * 2

    @Converter.register("km_to_m")
    def km_to_m(km):
        return km * 1000

    assert callable(double) and double(4) == 8, "register() must return the original function"
    assert Converter.convert("double", 21) == 42, "convert('double', 21) should be 42"
    assert Converter.convert("km_to_m", 1.5) == 1500, "convert('km_to_m', 1.5) should be 1500"
    assert Converter.available() == ["double", "km_to_m"], f"available() -> {Converter.available()!r}"
    try:
        Converter.convert("nope", 1)
        assert False, "convert() with an unknown name should raise KeyError"
    except KeyError:
        pass


def _test_ex8():
    p = Point.from_tuple((3, 4))
    assert isinstance(p, Point) and (p.x, p.y) == (3, 4), "from_tuple((3, 4)) -> Point(3, 4)"
    o = Point.origin()
    assert isinstance(o, Point) and (o.x, o.y) == (0, 0), "origin() -> Point(0, 0)"
    assert Point.distance(o, p) == 5.0, "distance from (0,0) to (3,4) is 5.0"

    class LabeledPoint(Point):
        pass

    assert type(LabeledPoint.from_tuple((1, 2))) is LabeledPoint, "from_tuple must use cls(...)"
    assert type(LabeledPoint.origin()) is LabeledPoint, "origin must use cls(...)"


if __name__ == "__main__":
    print("Day 32 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Employee", _test_ex1),
        _check("Exercise 2 - Robot population", _test_ex2),
        _check("Exercise 3 - Temperature", _test_ex3),
        _check("Exercise 4 - Person constructors", _test_ex4),
        _check("Exercise 5 - Pizza factories", _test_ex5),
        _check("Exercise 6 - Fix the shared list", _test_ex6),
        _check("Exercise 7 - Converter registry", _test_ex7),
        _check("Exercise 8 - Subclass-friendly Point", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
