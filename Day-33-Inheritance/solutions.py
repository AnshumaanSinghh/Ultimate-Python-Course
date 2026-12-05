"""
Day 33 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import json
import math


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Override speak()
# -----------------------------------------------------------------------------
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."


class Cat(Animal):
    # Same name as Animal.speak -> Python finds Cat.speak first (it's earlier
    # in the MRO: Cat, Animal, object), so this version wins for cats.
    def speak(self):
        return f"{self.name} says meow"


class Cow(Animal):
    def speak(self):
        return f"{self.name} says moo"


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - super().__init__
# -----------------------------------------------------------------------------
class Vehicle:
    def __init__(self, make, model, wheels):
        self.make = make
        self.model = model
        self.wheels = wheels

    def describe(self):
        return f"{self.make} {self.model} with {self.wheels} wheels"


class Car(Vehicle):
    def __init__(self, make, model):
        # Delegate to the parent so the attribute-setting logic lives in ONE place.
        # The subclass only decides what is special about it: 4 wheels.
        super().__init__(make, model, wheels=4)


class Motorcycle(Vehicle):
    def __init__(self, make, model):
        super().__init__(make, model, wheels=2)

    # PRO VERSION: if the only difference is a constant, a class attribute can
    # replace the __init__ override entirely:
    #     class Vehicle:
    #         WHEELS = 4
    #         def __init__(self, make, model):
    #             ...; self.wheels = self.WHEELS
    #     class Motorcycle(Vehicle):
    #         WHEELS = 2


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Extend a method with super()
# -----------------------------------------------------------------------------
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        return f"{self.name} earns {self.salary}"


class Manager(Employee):
    def __init__(self, name, salary, reports=None):
        super().__init__(name, salary)
        # `reports or []` would also work, but it would REPLACE an empty list the
        # caller passed in on purpose. `is None` is the precise check.
        self.reports = [] if reports is None else reports

    def describe(self):
        # Extend instead of copy-pasting the parent's f-string: if Employee's
        # wording changes, Manager picks it up automatically.
        return f"{super().describe()}, manages {len(self.reports)}"


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Shape hierarchy
# -----------------------------------------------------------------------------
class Shape:
    def area(self):
        raise NotImplementedError("subclasses must implement area()")

    def describe(self):
        # self.area() calls the SUBCLASS's area - the base class doesn't need
        # to know which shapes exist. That's polymorphism (tomorrow's topic).
        return f"{type(self).__name__} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


def total_area(shapes):
    # total_area doesn't care WHICH shapes it gets - only that each has .area().
    return round(sum(shape.area() for shape in shapes), 2)


# PRO VERSION: tomorrow you'll make Shape an abstract base class (abc.ABC with
# @abstractmethod), so forgetting area() fails when the object is CREATED,
# not later when area() is called.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A JsonMixin
# -----------------------------------------------------------------------------
class JsonMixin:
    def to_json(self):
        # vars(self) is the instance's attribute dict: {'title': ..., 'pages': ...}
        return json.dumps(vars(self), sort_keys=True)

    @classmethod
    def from_json(cls, text):
        # cls is Book when called as Book.from_json(...), so the mixin works for
        # ANY class it's mixed into without knowing about it.
        # cls(**data) turns {"title": "Dune", "pages": 412} into
        # cls(title="Dune", pages=412).
        return cls(**json.loads(text))

    # GOTCHA: this assumes attribute names match __init__ parameter names.
    # PRO VERSION: dataclasses (Day 37) give you dataclasses.asdict() and a
    # predictable __init__, which makes this pattern robust.


class Book(JsonMixin):
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Composition: a Car HAS an engine
# -----------------------------------------------------------------------------
class Engine:
    def start(self):
        return "vroom"


class ElectricEngine:
    def start(self):
        return "hmmm"


class GarageCar:
    def __init__(self, make, engine=None):
        self.make = make
        # GOTCHA: `def __init__(self, make, engine=Engine())` would create ONE
        # engine when the function is defined and share it between all cars
        # (the mutable-default trap from Day 15). None + a check avoids it.
        self.engine = engine if engine is not None else Engine()

    def start(self):
        # DELEGATION: the car forwards the work to the object it owns.
        return f"{self.make}: {self.engine.start()}"

    def swap_engine(self, new_engine):
        # Composition lets us change behaviour at RUNTIME. With inheritance
        # (class Car(Engine)) the engine type is fixed forever.
        self.engine = new_engine

    # NOTE: GarageCar works with ANY object that has a start() method - Engine
    # and ElectricEngine don't share a base class. That's duck typing (Day 34).


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Cooperative multiple inheritance
# -----------------------------------------------------------------------------
# MRO of Robot: Robot -> Loud -> Fast -> Base -> object
# Every class calls super().__init__(**kwargs), so the call chain follows the
# MRO exactly, and Base (shared by Loud and Fast) runs only ONCE.
class Base:
    def __init__(self, **kwargs):
        self.calls.append("Base")
        # object.__init__() accepts no extra arguments. If kwargs still has
        # something here, a caller passed an argument nobody consumed - and
        # object will raise TypeError, which is exactly what we want.
        super().__init__(**kwargs)


class Loud(Base):
    def __init__(self, volume=5, **kwargs):
        self.volume = volume
        self.calls.append("Loud")
        # super() here is NOT Base when self is a Robot - it's Fast, the next
        # class in Robot's MRO. Loud doesn't know Fast exists, and doesn't need to.
        super().__init__(**kwargs)


class Fast(Base):
    def __init__(self, speed=10, **kwargs):
        self.speed = speed
        self.calls.append("Fast")
        super().__init__(**kwargs)


class Robot(Loud, Fast):
    def __init__(self, name, **kwargs):
        self.name = name
        self.calls = ["Robot"]      # create the list before anyone appends to it
        super().__init__(**kwargs)  # volume/speed travel along in kwargs

    # GOTCHA: if Loud called Base.__init__(self) directly instead of super(),
    # Fast.__init__ would be SKIPPED. Mixing direct calls and super() breaks
    # cooperative inheritance - use super() everywhere.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Auto-registering plugins with __init_subclass__
# -----------------------------------------------------------------------------
class Plugin:
    registry = {}

    # __init_subclass__ is an implicit classmethod: `cls` is the NEW subclass.
    # Keyword arguments in the class statement (name="greet") arrive here.
    def __init_subclass__(cls, name=None, **kwargs):
        super().__init_subclass__(**kwargs)   # stay cooperative with other bases
        # Write to Plugin.registry, not cls.registry - both find the same dict
        # here, but naming Plugin makes it obvious there's ONE shared registry.
        Plugin.registry[name or cls.__name__.lower()] = cls

    @classmethod
    def create(cls, name, *args, **kwargs):
        try:
            plugin_class = cls.registry[name]
        except KeyError:
            raise KeyError(f"no plugin named {name!r}; known: {sorted(cls.registry)}") from None
        return plugin_class(*args, **kwargs)

    # PRO TIP: this is how many frameworks discover commands, serializers or
    # model classes: merely DEFINING (importing) a subclass registers it.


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
    print("Day 33 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
