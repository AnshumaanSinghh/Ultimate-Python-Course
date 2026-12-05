# Day 33 - Inheritance

> **Phase 4 - Object-Oriented Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 32 - Class & Static Methods](../Day-32-Class-and-Static-Methods/README.md) · [🏠 Course Home](../README.md) · [Day 34 - Polymorphism & ABCs ➡️](../Day-34-Polymorphism-and-ABCs/README.md)

---

## 🎯 What you'll learn today

- How a **subclass** inherits attributes and methods from a **base class**
- How to **override** a method, and **extend** it with `super()`
- `isinstance()` vs `issubclass()` vs `type()`
- **Multiple inheritance**, the **MRO** (method resolution order) and **mixins**
- Why `super()` means "next in the MRO", not "my parent"
- When to prefer **composition** ("has-a") over inheritance ("is-a")

---

## 📖 Lesson

### 1. The idea: "is-a" relationships

A `Cat` **is an** `Animal`. A `Manager` **is an** `Employee`. Inheritance lets you
write the shared parts once, in a **base class** (parent), and reuse them in
**subclasses** (children):

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating"

    def speak(self):
        return "..."

class Cat(Animal):             # Cat inherits everything from Animal
    def speak(self):           # ...and overrides speak()
        return f"{self.name} says meow"

tom = Cat("Tom")
print(tom.eat())               # Tom is eating   (inherited)
print(tom.speak())             # Tom says meow   (overridden)
```

### 2. Overriding and extending with `super()`

**Override:** define a method with the same name in the subclass.
**Extend:** override it but call the parent's version with `super()`:

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def describe(self):
        return f"{self.name} earns {self.salary}"

class Manager(Employee):
    def __init__(self, name, salary, reports=None):
        super().__init__(name, salary)     # let Employee set name & salary
        self.reports = reports or []       # then add what's new

    def describe(self):
        base = super().describe()          # reuse the parent's text
        return f"{base} and manages {len(self.reports)} people"
```

> If a subclass defines `__init__`, the parent's `__init__` does **not** run
> automatically. Call `super().__init__(...)`.

### 3. Checking types

```python
isinstance(tom, Cat)       # True
isinstance(tom, Animal)    # True  - a Cat IS an Animal
issubclass(Cat, Animal)    # True
type(tom) is Animal        # False - type() is exact; prefer isinstance()
```

Every class ultimately inherits from `object`. That's where default methods like
`__str__` and `__eq__` come from.

### 4. Multi-level inheritance

```python
class Animal: ...
class Mammal(Animal): ...
class Dog(Mammal): ...      # Dog -> Mammal -> Animal -> object
```

Keep hierarchies **shallow**. More than 2-3 levels is usually hard to follow.

### 5. Multiple inheritance and the MRO

A class can have several bases. Python decides where to look up methods using
the **Method Resolution Order (MRO)**:

```python
class A:
    def hello(self): return "A"
class B(A):
    def hello(self): return "B"
class C(A):
    def hello(self): return "C"
class D(B, C):
    pass

print(D().hello())                     # B
print([k.__name__ for k in D.__mro__]) # ['D', 'B', 'C', 'A', 'object']
```

This "diamond" shape is handled cleanly: each class appears **once**, children
before parents, and left-to-right order of bases is respected.

### 6. Mixins: small, reusable add-ons

A **mixin** is a small class that adds one capability and isn't meant to be used
on its own:

```python
import json

class JsonMixin:
    def to_json(self):
        return json.dumps(self.__dict__)

class User(JsonMixin, Person):     # mixins go FIRST (leftmost)
    ...

User("ana", 30).to_json()          # '{"name": "ana", "age": 30}'
```

### 7. Composition vs inheritance

Inheritance is a strong coupling: the subclass gets **everything** from the parent,
including methods that may not make sense. **Composition** means building an object
out of other objects ("**has-a**"):

```python
class Engine:
    def start(self): return "vroom"

class Car:                      # a Car HAS an Engine - it isn't one
    def __init__(self):
        self.engine = Engine()

    def start(self):
        return self.engine.start()
```

**Rule of thumb:** use inheritance only for a true "is-a" relationship where the
subclass can be used anywhere the parent is expected. Otherwise, compose.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Overriding `__init__` without calling `super().__init__()` | Parent attributes never get set, so later `AttributeError` | Call `super().__init__(...)` first |
| `Parent.__init__(self, ...)` in multiple inheritance | Some `__init__`s run twice, others never | Use `super()` consistently in every class |
| `class Stack(list)` just to reuse `append` | Users can call `insert(0, x)` and break the stack's rules | Compose: `self._items = []` |
| `type(obj) == Animal` checks | Subclasses are rejected | `isinstance(obj, Animal)` |
| Deep hierarchies (`A -> B -> C -> D -> E`) | Hard to know where behaviour comes from | Keep it shallow; prefer composition and mixins |
| Subclassing `dict` and overriding `__setitem__` | `update()` and the constructor bypass your override | Subclass `collections.UserDict` instead |

---

## 🧠 Pro Corner

**C3 linearization.** The MRO is computed with the C3 algorithm. It guarantees
(1) a class comes before its parents, (2) the left-to-right order of bases is
kept, and (3) the order is consistent with every parent's own MRO. If those rules
can't all be satisfied, Python refuses to create the class:

```python
class X: pass
class Y(X): pass
class Z(X, Y): pass   # TypeError: Cannot create a consistent method resolution order
```

**`super()` means "next in the MRO of `type(self)`".** In `D(B, C)`, a
`super().hello()` inside `B` calls **`C.hello`**, not `A.hello`, when `self`
is a `D`. That's why **cooperative** multiple inheritance works: each class
calls `super()`, and every class in the MRO runs exactly once.

```python
class Base:
    def __init__(self, **kwargs):
        super().__init__(**kwargs)      # object.__init__ takes no extra args
class Named(Base):
    def __init__(self, name, **kwargs):
        self.name = name
        super().__init__(**kwargs)      # pass the rest along the chain
```

The convention: accept `**kwargs`, take what you need, and forward the rest.

**How zero-argument `super()` works.** The compiler creates a hidden `__class__`
cell in methods that use `super`. At runtime `super()` becomes
`super(__class__, self)`. That's why it fails in plain functions defined outside a class.

**Liskov Substitution Principle (LSP).** A subclass should work anywhere its
parent does: same method signatures, no stronger preconditions, no weaker
guarantees. The classic violation is `Square(Rectangle)`, where setting width
on a square silently changes its height.

**`__init_subclass__`** runs whenever a class is subclassed. It makes automatic
plugin registries easy without metaclasses:

```python
class Plugin:
    registry = {}
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Plugin.registry[cls.__name__.lower()] = cls
```

**Inheriting from built-ins.** C-implemented methods of `dict`, `list` and `str`
don't call your overridden dunder methods (`dict.update` ignores your
`__setitem__`). `collections.UserDict` / `UserList` / `UserString` are written
in Python and route everything through the overridable methods.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py) and run `python exercises.py` to check yourself.

| # | Exercise | Level |
|---|----------|-------|
| 1 | `Animal` subclasses that override `speak()` | 🟢 |
| 2 | `Vehicle` → `Car` / `Motorcycle` with `super().__init__` | 🟢 |
| 3 | `Manager` that extends `describe()` | 🟢 |
| 4 | `Shape` hierarchy and `total_area()` | 🟡 |
| 5 | A `JsonMixin` | 🟡 |
| 6 | Composition: a `Stack` that is NOT a list | 🟡 |
| 7 | Cooperative multiple inheritance | 🔴 |
| 8 | Auto-registering plugins with `__init_subclass__` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the MRO and how can you see it?</b></summary>

The Method Resolution Order is the order Python searches classes for an attribute.
It's computed with C3 linearization. View it with `ClassName.__mro__` or
`ClassName.mro()`.
</details>

<details>
<summary><b>Q2. Does <code>super()</code> always call the parent class?</b></summary>

No. It calls the **next class in the MRO of the instance's type**. In multiple
inheritance that can be a sibling class. This is what makes cooperative
`super()` chains run every class exactly once.
</details>

<details>
<summary><b>Q3. What is the diamond problem and how does Python solve it?</b></summary>

When `D(B, C)` and both `B` and `C` inherit from `A`, a naive lookup could
visit `A` twice or in the wrong order. Python's C3 MRO puts `A` once, after both
`B` and `C` (`D, B, C, A, object`), and `super()` follows that order.
</details>

<details>
<summary><b>Q4. When would you choose composition over inheritance?</b></summary>

When the relationship is "has-a" or "uses-a", when you only need *part* of
another class's behaviour, or when you want to swap implementations at runtime.
Inheritance exposes the parent's whole interface and couples you to its internals.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can override a method and extend one with `super()`
- [ ] I always call `super().__init__()` when a subclass defines `__init__`
- [ ] I can read a class's `__mro__` and predict which method runs
- [ ] I can explain composition vs inheritance with an example
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I wrote a cooperative `**kwargs` chain and an `__init_subclass__` registry

---

## 📚 Further reading

- [Tutorial - Inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [`super()`](https://docs.python.org/3/library/functions.html#super)
- [The Python 2.3 Method Resolution Order (C3)](https://docs.python.org/3/howto/mro.html)
- [`__init_subclass__`](https://docs.python.org/3/reference/datamodel.html#object.__init_subclass__)
- [Raymond Hettinger - "Python's super() considered super!"](https://rhettinger.wordpress.com/2011/05/26/super-considered-super/)

---

[⬅️ Day 32](../Day-32-Class-and-Static-Methods/README.md) · [🏠 Course Home](../README.md) · [Day 34 ➡️](../Day-34-Polymorphism-and-ABCs/README.md)
