"""
Day 33 - Exercises
==================

How to work through this file
-----------------------------
1. Replace every `pass  # TODO: write your code here` with real code.
   Classes marked "PROVIDED" are already complete - don't change them.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import json
import math


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Override speak()
# -----------------------------------------------------------------------------
class Animal:  # PROVIDED
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Cat(Animal):
    def speak(self):
        """Return '<name> says meow'."""
        pass  # TODO: write your code here


class Cow(Animal):
    def speak(self):
        """Return '<name> says moo'."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - super().__init__
# -----------------------------------------------------------------------------
class Vehicle:  # PROVIDED
    def __init__(self, make, model, wheels):
        self.make = make
        self.model = model
        self.wheels = wheels

    def describe(self):
        return f"{self.make} {self.model} with {self.wheels} wheels"


class Car(Vehicle):
    def __init__(self, make, model):
        """Call the parent's __init__ with wheels=4."""
        pass  # TODO: write your code here


class Motorcycle(Vehicle):
    def __init__(self, make, model):
        """Call the parent's __init__ with wheels=2."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Extend a method with super()
# -----------------------------------------------------------------------------
class Employee:  # PROVIDED
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        return f"{self.name} earns {self.salary}"


class Manager(Employee):
    """A manager has a list of reports (other employees).

    - __init__(name, salary, reports=None): reuse Employee.__init__ via super();
      store reports, using a NEW empty list when reports is None.
    - describe(): the parent's text + ", manages N"  e.g.
      'Bo earns 80000, manages 2'
    """

    def __init__(self, name, salary, reports=None):
        pass  # TODO: write your code here

    def describe(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Shape hierarchy
# -----------------------------------------------------------------------------
class Shape:  # PROVIDED
    def area(self):
        raise NotImplementedError("subclasses must implement area()")

    def describe(self):
        return f"{type(self).__name__} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        pass  # TODO: write your code here

    def area(self):
        pass  # TODO: pi * r squared (use math.pi)


class Square(Shape):
    def __init__(self, side):
        pass  # TODO: write your code here

    def area(self):
        pass  # TODO: write your code here


def total_area(shapes):
    """Return the sum of the areas of all shapes, rounded to 2 decimals."""
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A JsonMixin
# -----------------------------------------------------------------------------
class JsonMixin:
    """Gives any class JSON powers.

    - to_json(): JSON text of the object's attributes (vars(self)),
      with sort_keys=True.
    - from_json(text): CLASS method - build a new instance from that JSON by
      passing the keys as keyword arguments: cls(**data).
    """

    def to_json(self):
        pass  # TODO: write your code here

    @classmethod
    def from_json(cls, text):
        pass  # TODO: write your code here


class Book(JsonMixin):  # PROVIDED - uses your mixin
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Composition: a Car HAS an engine
# -----------------------------------------------------------------------------
class Engine:  # PROVIDED
    def start(self):
        return "vroom"


class ElectricEngine:  # PROVIDED
    def start(self):
        return "hmmm"


class GarageCar:
    """A car that HAS an engine (composition, not inheritance).

    - __init__(make, engine=None): store make; store the given engine, or a
      brand-new Engine() if none is given. (Two cars must never share one
      engine - so don't write engine=Engine() in the signature!)
    - start(): return '<make>: <engine.start()>'   e.g. 'Volvo: vroom'
    - swap_engine(new_engine): replace the engine.
    """

    def __init__(self, make, engine=None):
        pass  # TODO: write your code here

    def start(self):
        pass  # TODO: write your code here

    def swap_engine(self, new_engine):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Cooperative multiple inheritance
# -----------------------------------------------------------------------------
# Make every __init__ cooperative so that
#     r = Robot("R2", volume=9, speed=99)
# gives r.calls == ["Robot", "Loud", "Fast", "Base"], r.volume == 9,
# r.speed == 99, and Base.__init__ runs exactly ONCE.
#
#   - Robot.__init__(name, **kwargs): store name, set self.calls = ["Robot"],
#     then call super().__init__(**kwargs)
#   - Loud.__init__(volume=5, **kwargs): store volume, append "Loud", super()...
#   - Fast.__init__(speed=10, **kwargs): store speed, append "Fast", super()...
#   - Base.__init__(**kwargs): append "Base", then super().__init__(**kwargs)
# -----------------------------------------------------------------------------
class Base:
    def __init__(self, **kwargs):
        pass  # TODO: write your code here


class Loud(Base):
    def __init__(self, volume=5, **kwargs):
        pass  # TODO: write your code here


class Fast(Base):
    def __init__(self, speed=10, **kwargs):
        pass  # TODO: write your code here


class Robot(Loud, Fast):
    def __init__(self, name, **kwargs):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Auto-registering plugins with __init_subclass__
# -----------------------------------------------------------------------------
class Plugin:
    """Every subclass registers itself automatically.

        class Greeter(Plugin, name="greet"):   # registered as "greet"
            ...
        class Shouter(Plugin):                 # registered as "shouter"
            ...

    - __init_subclass__(cls, name=None, **kwargs): call
      super().__init_subclass__(**kwargs), then store cls in Plugin.registry
      under `name`, or the lower-cased class name if no name was given.
    - create(name, *args, **kwargs): CLASS method that builds an instance of the
      registered class; raise KeyError for unknown names.
    """

    registry = {}

    def __init_subclass__(cls, name=None, **kwargs):
        pass  # TODO: write your code here

    @classmethod
    def create(cls, name, *args, **kwargs):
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


def _test_ex1():
    assert Cat("Tom").speak() == "Tom says meow", f"Cat('Tom').speak() -> {Cat('Tom').speak()!r}"
    assert Cow("Daisy").speak() == "Daisy says moo", f"Cow('Daisy').speak() -> {Cow('Daisy').speak()!r}"
    assert isinstance(Cat("x"), Animal), "Cat must inherit from Animal"


def _test_ex2():
    car = Car("Toyota", "Corolla")
    assert getattr(car, "wheels", None) == 4, "Car should have 4 wheels (call super().__init__)"
    assert car.describe() == "Toyota Corolla with 4 wheels", f"describe() -> {car.describe()!r}"
    bike = Motorcycle("Honda", "CB500")
    assert getattr(bike, "wheels", None) == 2, "Motorcycle should have 2 wheels"
    assert bike.make == "Honda", "make should be stored by the parent __init__"


def _test_ex3():
    ana = Employee("Ana", 50000)
    cy = Employee("Cy", 40000)
    bo = Manager("Bo", 80000, [ana, cy])
    assert getattr(bo, "name", None) == "Bo", "Manager must call super().__init__ to set name"
    assert bo.describe() == "Bo earns 80000, manages 2", f"describe() -> {bo.describe()!r}"
    di = Manager("Di", 90000)
    assert di.reports == [] and di.describe() == "Di earns 90000, manages 0", "reports should default to []"
    di.reports.append(ana)
    assert Manager("Ed", 1).reports == [], "each Manager needs its OWN reports list"


def _test_ex4():
    c, s = Circle(1), Square(3)
    assert round(c.area(), 5) == round(math.pi, 5), "Circle(1).area() should be pi"
    assert s.area() == 9, "Square(3).area() should be 9"
    assert s.describe() == "Square with area 9.00", f"describe() -> {s.describe()!r}"
    assert total_area([c, s, Square(1)]) == 13.14, f"total_area -> {total_area([c, s, Square(1)])!r}"
    assert total_area([]) == 0, "total_area([]) should be 0"


def _test_ex5():
    book = Book("Dune", 412)
    text = book.to_json()
    assert text == '{"pages": 412, "title": "Dune"}', f"to_json() -> {text!r}"
    copy = Book.from_json(text)
    assert isinstance(copy, Book), "from_json should return a Book (use cls)"
    assert (copy.title, copy.pages) == ("Dune", 412), "from_json should restore the attributes"


def _test_ex6():
    car = GarageCar("Volvo")
    assert isinstance(getattr(car, "engine", None), Engine), "a car without an engine argument gets Engine()"
    assert car.start() == "Volvo: vroom", f"start() -> {car.start()!r}"
    assert not isinstance(car, Engine), "GarageCar must NOT inherit from Engine"
    car.swap_engine(ElectricEngine())
    assert car.start() == "Volvo: hmmm", "after swap_engine(ElectricEngine()), start() -> 'Volvo: hmmm'"
    assert GarageCar("A").engine is not GarageCar("B").engine, "two cars must not share an engine"


def _test_ex7():
    r = Robot("R2", volume=9, speed=99)
    assert getattr(r, "calls", None) == ["Robot", "Loud", "Fast", "Base"], \
        f"calls should be ['Robot', 'Loud', 'Fast', 'Base'], got {getattr(r, 'calls', None)!r}"
    assert (r.name, r.volume, r.speed) == ("R2", 9, 99), "name/volume/speed not stored correctly"
    default = Robot("R3")
    assert (default.volume, default.speed) == (5, 10), "defaults should be volume=5, speed=10"


def _test_ex8():
    Plugin.registry = {}

    class Greeter(Plugin, name="greet"):
        def __init__(self, who="world"):
            self.who = who

    class Shouter(Plugin):
        pass

    assert Plugin.registry.get("greet") is Greeter, "Greeter should be registered as 'greet'"
    assert Plugin.registry.get("shouter") is Shouter, "Shouter should be registered as 'shouter'"
    g = Plugin.create("greet", who="Ana")
    assert isinstance(g, Greeter) and g.who == "Ana", "create('greet', who='Ana') should build a Greeter"
    try:
        Plugin.create("missing")
        assert False, "create() with an unknown name should raise KeyError"
    except KeyError:
        pass


if __name__ == "__main__":
    print("Day 33 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Override speak()", _test_ex1),
        _check("Exercise 2 - super().__init__", _test_ex2),
        _check("Exercise 3 - Manager.describe()", _test_ex3),
        _check("Exercise 4 - Shape hierarchy", _test_ex4),
        _check("Exercise 5 - JsonMixin", _test_ex5),
        _check("Exercise 6 - Composition", _test_ex6),
        _check("Exercise 7 - Cooperative super()", _test_ex7),
        _check("Exercise 8 - Plugin registry", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
