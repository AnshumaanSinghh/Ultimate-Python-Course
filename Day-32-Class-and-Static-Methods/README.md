# Day 32 - Class & Static Methods

> **Phase 4 - Object-Oriented Python** · ⏱️ ~50 min · Level: 🟡 Intermediate

[⬅️ Day 31 - Classes & Objects](../Day-31-Classes-and-Objects/README.md) · [🏠 Course Home](../README.md) · [Day 33 - Inheritance ➡️](../Day-33-Inheritance/README.md)

---

## 🎯 What you'll learn today

- The difference between **class attributes** (shared) and **instance attributes** (per object)
- How assigning on an instance **shadows** a class attribute
- The **mutable class attribute trap**, and how to avoid it
- `@classmethod`: methods that receive the **class** (`cls`), perfect for **alternative constructors**
- `@staticmethod`: plain helper functions that live inside a class
- How to choose between instance, class and static methods

---

## 📖 Lesson

### 1. Class attributes vs instance attributes

Attributes set on `self` belong to **one object**. Attributes written directly
in the class body belong to the **class** and are **shared by every instance**:

```python
class Pizza:
    restaurant = "Mario's"          # class attribute: one value, shared

    def __init__(self, size):
        self.size = size            # instance attribute: one per pizza

a, b = Pizza("small"), Pizza("large")
print(a.restaurant, b.restaurant)   # Mario's Mario's
Pizza.restaurant = "Luigi's"        # change it on the CLASS...
print(a.restaurant, b.restaurant)   # Luigi's Luigi's  ...every instance sees it
```

Typical uses: constants (`MAX_SPEED = 120`), defaults, and counters shared by all objects.

### 2. How lookup works and why shadowing happens

When you read `a.restaurant`, Python looks **on the instance first**, then on the
class. **Assigning** to `a.restaurant` always creates an *instance* attribute,
which hides (shadows) the class one for that object only:

```python
a.restaurant = "Home made"
print(a.restaurant)       # Home made  (instance attribute)
print(b.restaurant)       # Luigi's    (still the class attribute)
print(Pizza.restaurant)   # Luigi's
```

To change a shared value, assign on the **class**: `Pizza.restaurant = ...`
(or `type(self).restaurant = ...` inside a method).

### 3. The mutable class attribute trap ⚠️

```python
class Team:
    members = []                    # ONE list shared by every team!

    def add(self, name):
        self.members.append(name)   # mutates the shared list

red, blue = Team(), Team()
red.add("Ana")
print(blue.members)   # ['Ana']  😱
```

`self.members.append(...)` doesn't *assign*, it *mutates* the object found on
the class. **Fix:** create mutable values in `__init__`: `self.members = []`.

### 4. `@classmethod`: methods that get the class

A class method receives the **class itself** as its first argument, named `cls`
by convention. It can be called on the class without any instance:

```python
class Robot:
    population = 0

    def __init__(self, name):
        self.name = name
        Robot.population += 1

    @classmethod
    def how_many(cls):
        return cls.population

Robot("R2"); Robot("C3")
print(Robot.how_many())   # 2
```

### 5. Alternative constructors, the #1 use of `@classmethod`

Python only has one `__init__`, but class methods give you extra, *named* ways
to create objects:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):           # "Ana,30"
        name, age = text.split(",")
        return cls(name.strip(), int(age))  # cls(...) builds a new instance

    @classmethod
    def from_birth_year(cls, name, birth_year, current_year):
        return cls(name, current_year - birth_year)

ana = Person.from_string("Ana, 30")
bo = Person.from_birth_year("Bo", 1990, 2026)
```

The standard library does this everywhere: `dict.fromkeys()`,
`datetime.fromisoformat()`, `int.from_bytes()`.

> Use `cls(...)`, not `Person(...)`, so subclasses get **their own** type back (Day 33).

### 6. `@staticmethod`: helpers that live in the class

A static method receives **neither** `self` nor `cls`. It's a regular function
placed inside the class because it logically belongs there:

```python
class Temperature:
    @staticmethod
    def c_to_f(celsius):
        return celsius * 9 / 5 + 32

print(Temperature.c_to_f(100))   # 212.0
```

### 7. Which one should I use?

| Method type | First parameter | Can access | Use it for |
|-------------|-----------------|------------|------------|
| Instance method | `self` | the object **and** its class | Most methods: behaviour that uses an object's data |
| `@classmethod` | `cls` | the class (not a specific object) | Alternative constructors, class-wide counters/config, factories |
| `@staticmethod` | nothing | only its arguments | Utility functions related to the class |

All three can be called on an instance **or** on the class.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `members = []` as a class attribute, then `self.members.append(x)` | Every instance shares (and modifies) the same list | Create mutable attributes in `__init__` |
| `self.count += 1` to update a shared counter | Creates an *instance* attribute; the class counter never changes | `type(self).count += 1` or `ClassName.count += 1` |
| Forgetting the decorator on `def from_string(cls, text)` | `Person.from_string("x")` binds `"x"` to `cls` and fails | Add `@classmethod` |
| `return Person(...)` inside a classmethod | Subclasses get a `Person` back instead of their own type | `return cls(...)` |
| Using `@staticmethod` when you need the class | You end up hard-coding the class name | Use `@classmethod` |
| Making everything static "to be safe" | It's just a module of functions in disguise | Use a module-level function if it doesn't relate to the class |

---

## 🧠 Pro Corner

**Attribute lookup in detail.** `obj.attr` calls `type(obj).__getattribute__`,
which:

1. Searches the class and its MRO for `attr`. If it finds a **data descriptor**
   (an object defining `__set__`, like `property`), its `__get__` wins.
2. Otherwise returns `obj.__dict__["attr"]` if present.
3. Otherwise uses the class attribute (calling `__get__` on non-data descriptors such as functions).
4. Otherwise calls `__getattr__` if defined, else raises `AttributeError`.

**`classmethod` and `staticmethod` are descriptors.**
`classmethod.__get__(obj, owner)` returns a method bound to `owner` (the class).
`staticmethod.__get__` returns the plain function unchanged. Functions
themselves are non-data descriptors that bind to the instance. That's all
the "magic" there is.

**Polymorphic constructors.** Because `cls` is whatever class the method was
called on, `Subclass.from_string(...)` returns a `Subclass`. Hard-coding the
class name breaks this. It's why `dict.fromkeys` on a `Counter` or
`OrderedDict` returns the right type.

**Registry pattern.** A class-level dict plus a decorator classmethod lets
plugins register themselves:

```python
class Converter:
    _registry = {}

    @classmethod
    def register(cls, name):
        def decorator(func):
            cls._registry[name] = func
            return func
        return decorator

@Converter.register("km_to_miles")
def km_to_miles(km): return km * 0.621371
```

Frameworks use this for URL routes, serializers and CLI commands. On Day 33
you'll meet `__init_subclass__`, which registers *subclasses* automatically.

**Static method or module function?** Python has modules, so a function that
doesn't need the class is often better as a module-level function. Choose
`@staticmethod` when the function is part of the class's *public interface* and
callers think of it as `Temperature.c_to_f`, or when subclasses might override it.

**Class attribute counters aren't thread-safe.** `Robot.population += 1` is a
read-modify-write. Under threads, guard it with a `threading.Lock`
(Day 44) or use `itertools.count()`.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py) and run `python exercises.py` to check yourself.

| # | Exercise | Level |
|---|----------|-------|
| 1 | `Employee` with a shared raise percentage | 🟢 |
| 2 | `Robot` population counter | 🟢 |
| 3 | `Temperature` static converters | 🟢 |
| 4 | `Person` alternative constructors | 🟡 |
| 5 | `Pizza` factory class methods | 🟡 |
| 6 | Fix the shared-list bug in `Team` | 🟡 |
| 7 | A `Converter` registry | 🔴 |
| 8 | Subclass-friendly constructors | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the difference between <code>@classmethod</code> and <code>@staticmethod</code>?</b></summary>

A classmethod receives the class (`cls`) as its first argument, so it can read
class state and create instances (`cls(...)`), including for subclasses. A
staticmethod receives no automatic argument. It's an ordinary function
namespaced inside the class.
</details>

<details>
<summary><b>Q2. Why does <code>self.counter += 1</code> not update a class-level counter?</b></summary>

`self.counter += 1` is `self.counter = self.counter + 1`. The read finds the
class attribute, but the **assignment** creates an instance attribute that
shadows it. Use `type(self).counter += 1`.
</details>

<details>
<summary><b>Q3. What is an alternative constructor? Give a standard-library example.</b></summary>

A classmethod that builds an instance from different input, for example
`datetime.fromisoformat("2026-12-02")`, `dict.fromkeys(keys)` or
`int.from_bytes(b"\x01\x00", "big")`. It gives creation paths clear names
instead of overloading `__init__` with flags.
</details>

<details>
<summary><b>Q4. Why is a mutable class attribute dangerous?</b></summary>

It's created once, when the class body runs, and shared by all instances.
Mutating it through any instance (`self.items.append`) affects every instance.
Initialise mutable state in `__init__`.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can explain why assigning on an instance shadows a class attribute
- [ ] I can spot and fix the mutable class attribute trap
- [ ] I can write an alternative constructor with `@classmethod` and `cls(...)`
- [ ] I know when a `@staticmethod` (or a plain function) is the right choice
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I built the registry and the subclass-friendly constructor

---

## 📚 Further reading

- [Tutorial - class and instance variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables)
- [`classmethod`](https://docs.python.org/3/library/functions.html#classmethod) and [`staticmethod`](https://docs.python.org/3/library/functions.html#staticmethod)
- [Descriptor HowTo Guide - static and class methods](https://docs.python.org/3/howto/descriptor.html#static-methods)

---

[⬅️ Day 31](../Day-31-Classes-and-Objects/README.md) · [🏠 Course Home](../README.md) · [Day 33 ➡️](../Day-33-Inheritance/README.md)
