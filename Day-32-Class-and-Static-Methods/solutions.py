"""
Day 32 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import math


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Employee with a shared raise percentage
# -----------------------------------------------------------------------------
class Employee:
    company = "PyCorp"
    raise_percent = 0.05

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def apply_raise(self):
        # self.raise_percent looks on the INSTANCE first, then the CLASS.
        # So by default every employee uses 0.05, but bo.raise_percent = 0.10
        # (an instance attribute) overrides it for Bo alone.
        self.salary = round(self.salary * (1 + self.raise_percent), 2)
        return self.salary

    # GOTCHA: writing Employee.raise_percent here would IGNORE per-employee
    # overrides. Choose deliberately: self.x (overridable) vs ClassName.x (fixed).


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Robot population counter
# -----------------------------------------------------------------------------
class Robot:
    population = 0

    def __init__(self, name):
        self.name = name
        # type(self) is the object's class. Assigning through it updates the
        # SHARED counter. `self.population += 1` would instead create an
        # instance attribute and leave the class counter untouched.
        type(self).population += 1

    def destroy(self):
        type(self).population -= 1

    @classmethod
    def how_many(cls):
        return cls.population

    # PRO TIP: type(self) vs Robot - with subclasses, type(self).population += 1
    # would create a separate counter on the subclass the first time it runs.
    # If you want ONE global count across all subclasses, use Robot.population.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Temperature static converters
# -----------------------------------------------------------------------------
class Temperature:
    # Static methods: they need nothing from an instance or the class - only
    # their argument. They live here because callers think "Temperature.c_to_f".
    @staticmethod
    def c_to_f(celsius):
        return round(celsius * 9 / 5 + 32, 2)

    @staticmethod
    def f_to_c(fahrenheit):
        return round((fahrenheit - 32) * 5 / 9, 2)

    @staticmethod
    def is_freezing(celsius):
        return celsius <= 0


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Person alternative constructors
# -----------------------------------------------------------------------------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):
        # "Ana, 30".split(",") -> ["Ana", " 30"]; unpacking into two names also
        # validates the shape: "Ana" or "a,b,c" raise ValueError automatically.
        name, age = text.split(",")
        return cls(name.strip(), int(age))   # int() ignores surrounding spaces

    @classmethod
    def from_birth_year(cls, name, birth_year, current_year):
        return cls(name, current_year - birth_year)

    # PRO VERSION: from_string could use str.partition, which never raises:
    #     name, sep, age = text.partition(",")
    #     if not sep: raise ValueError(f"expected 'name, age', got {text!r}")


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Pizza factory methods
# -----------------------------------------------------------------------------
class Pizza:
    def __init__(self, ingredients):
        self.ingredients = ingredients

    @classmethod
    def margherita(cls):
        # The list literal runs on EVERY call, so each pizza gets a new list.
        # GOTCHA: storing the list in a class attribute and passing it in would
        # make every margherita share (and mutate) the same list.
        return cls(["mozzarella", "tomatoes"])

    @classmethod
    def pepperoni(cls):
        return cls(["mozzarella", "tomatoes", "pepperoni"])

    # PRO VERSION: keep recipes as immutable tuples in a class attribute and copy
    # them into a new list:
    #     RECIPES = {"margherita": ("mozzarella", "tomatoes"), ...}
    #     @classmethod
    #     def from_recipe(cls, name): return cls(list(cls.RECIPES[name]))


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Fix the shared-list bug
# -----------------------------------------------------------------------------
class Team:
    # The class-level `members = []` is gone. The list is now created in
    # __init__, which runs once PER TEAM, so every team gets its own list.
    def __init__(self, name):
        self.name = name
        self.members = []

    def add_member(self, person):
        self.members.append(person)


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - A Converter registry
# -----------------------------------------------------------------------------
class Converter:
    _registry = {}

    @classmethod
    def register(cls, name):
        # register("km_to_miles") is called FIRST and returns `decorator`.
        # Python then calls decorator(km_to_miles) - that's what @ does.
        def decorator(func):
            cls._registry[name] = func
            return func              # return the original so it still works normally
        return decorator

    @classmethod
    def convert(cls, name, value):
        try:
            func = cls._registry[name]
        except KeyError:
            # Re-raise with a helpful message listing what IS available.
            raise KeyError(f"unknown converter {name!r}; available: {cls.available()}") from None
        return func(value)

    @classmethod
    def available(cls):
        return sorted(cls._registry)    # sorted() on a dict sorts its keys

    # PRO TIP: guard against accidental double registration in real code:
    #     if name in cls._registry: raise ValueError(f"{name!r} already registered")


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Subclass-friendly constructors
# -----------------------------------------------------------------------------
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def from_tuple(cls, pair):
        # *pair unpacks (x, y) into two arguments: cls(x, y).
        # Because we call cls - not Point - LabeledPoint.from_tuple(...) builds
        # a LabeledPoint. Hard-coding Point would silently "downgrade" it.
        return cls(*pair)

    @classmethod
    def origin(cls):
        return cls(0, 0)

    @staticmethod
    def distance(a, b):
        # math.hypot(dx, dy) = sqrt(dx**2 + dy**2), but more accurate and
        # without overflow for huge values.
        return math.hypot(b.x - a.x, b.y - a.y)

    # PRO VERSION: math.dist((a.x, a.y), (b.x, b.y)) (3.8+) works in any
    # number of dimensions.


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
    print("Day 32 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
