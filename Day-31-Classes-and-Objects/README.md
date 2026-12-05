# Day 31 - Classes & Objects

> **Phase 4 - Object-Oriented Python** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 30 - Project: Expense Tracker](../Day-30-Project-Expense-Tracker/README.md) · [🏠 Course Home](../README.md) · [Day 32 - Class & Static Methods ➡️](../Day-32-Class-and-Static-Methods/README.md)

---

## 🎯 What you'll learn today

- What **object-oriented programming (OOP)** is and why it's useful
- How to define a **class** and create **objects** (instances) from it
- What `__init__` and `self` really do
- How to give objects **attributes** (data) and **methods** (behaviour)
- How objects stay independent of each other, and how to inspect them
- When a class is a better choice than a dict plus some functions

---

## 📖 Lesson

### 1. Why classes?

On Day 30 every expense was a dict, and functions like `add_expense(expenses, ...)`
worked on it. That works, but nothing ties the data to the functions that belong
to it, and nothing stops someone writing `expense["amonut"]`.

A **class** bundles **data** (attributes) and **behaviour** (methods) into one new
type. Think of a class as a **blueprint** and objects as the **houses built from it**:

| Blueprint (class) | Houses (objects / instances) |
|-------------------|------------------------------|
| `Dog` | `rex`, `bella`, `max` |
| `BankAccount` | your account, my account |
| `str` (built in!) | `"hello"`, `"world"` |

You've used objects all along: `"hi".upper()` calls the `upper` **method** on a
`str` **object**.

### 2. Defining a class and creating objects

```python
class Dog:                     # class names use CapWords (PEP 8)
    def __init__(self, name, age):
        self.name = name       # attribute: data stored ON this object
        self.age = age

    def bark(self):            # method: a function that belongs to the class
        return f"{self.name} says woof!"


rex = Dog("Rex", 3)            # create (instantiate) an object
bella = Dog("Bella", 5)

print(rex.name)                # Rex
print(bella.bark())            # Bella says woof!
```

- `Dog("Rex", 3)` creates a new, empty object and then calls `__init__` to fill it in.
- `__init__` ("dunder init") is the **initialiser**. It sets up the object's starting attributes.
- `self.name = name` stores the value **on that particular object**.

### 3. What is `self`?

`self` is the object the method is working on. When you write

```python
rex.bark()
```

Python actually calls

```python
Dog.bark(rex)
```

So inside `bark`, `self` **is** `rex`. That's how one method can serve every dog:
it reads whichever object it was called on. `self` is only a convention, but
**always** use it.

### 4. Attributes: reading, changing, adding

```python
rex.age = 4                # change an attribute
print(rex.age)             # 4
print(bella.age)           # 5 - bella is a separate object, untouched

rex.tricks = ["sit"]       # you CAN add new attributes later...
# ...but define every attribute in __init__ so all objects have the same shape.
```

### 5. Methods that change the object

Methods can update the object's own data. That is how objects **remember state**:

```python
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self, step=1):
        self.value += step

c = Counter()
c.increment()
c.increment(5)
print(c.value)   # 6
```

### 6. Objects are independent, but variables are just names

```python
a = Counter()
b = Counter()
a.increment()
print(a.value, b.value)   # 1 0  -> two separate objects

c = a                     # NOT a copy - c and a are two names for ONE object
c.increment()
print(a.value)            # 2
print(c is a)             # True
```

### 7. Inspecting objects

```python
type(rex)                 # <class '__main__.Dog'>
isinstance(rex, Dog)      # True
vars(rex)                 # {'name': 'Rex', 'age': 4, 'tricks': ['sit']}
hasattr(rex, "bark")      # True
print(rex)                # <__main__.Dog object at 0x...>  (Day 35 makes this pretty)
```

### 8. Dict + functions, or a class?

Use a class when you have **data plus behaviour that always go together**, you
need **many objects of the same shape**, or the data must stay **valid**
(e.g. a balance that can never go negative). For a quick, one-off bundle of
values, a dict (or a tuple) is fine.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting `self` in the method definition: `def bark():` | `TypeError: bark() takes 0 positional arguments but 1 was given` | The first parameter of every instance method is `self` |
| `name = name` instead of `self.name = name` in `__init__` | The value is lost when `__init__` ends; later `AttributeError` | Store data on `self` |
| Calling the method without `()`: `rex.bark` | You get a *method object*, not the result | `rex.bark()` |
| Typo: `def __int__(self):` | Your initialiser never runs (`__int__` is for `int()`!) | Spell it `__init__`, with two underscores each side |
| `Dog.bark()` (calling on the class) | `TypeError: missing 1 required positional argument: 'self'` | Call on an instance: `rex.bark()` |
| Thinking `b = a` copies an object | Changes through `b` show up in `a` | Create a new object (or use `copy.copy`) |

---

## 🧠 Pro Corner

**Object creation is two steps.** `Dog("Rex", 3)` calls `type.__call__`, which
runs `Dog.__new__(Dog)` to *allocate* the object, then
`Dog.__init__(obj, "Rex", 3)` to *initialise* it. That's why `__init__` must
return `None`. You'll override `__new__` only for immutable types and singletons.

**Instance `__dict__` and attribute lookup.** Each instance stores its
attributes in a dict: `rex.__dict__`. When you read `rex.bark`, Python checks:

1. **Data descriptors** on the class (like `property`, Day 36)
2. The instance's own `__dict__`
3. Non-data descriptors and plain attributes on the class, then its base classes (MRO, Day 33)

Methods live on the **class**, not on each instance, so 10,000 dogs share one `bark` function.

**Bound methods.** Functions are *descriptors*. Accessing `rex.bark` runs
`Dog.__dict__["bark"].__get__(rex, Dog)`, which returns a **bound method**: a
small object holding both the function (`__func__`) and the instance
(`__self__`). That's how `self` gets filled in:

```python
m = rex.bark
m.__self__ is rex          # True
m.__func__ is Dog.bark     # True
rex.bark is rex.bark       # False! a new bound method is created on each access
```

**Classes are objects too.** `type(Dog)` is `type`. You can pass classes around,
store them in dicts, and even create them dynamically:
`Cat = type("Cat", (), {"sound": "meow"})`. Everything in Python, including
functions, modules and classes, is an object with a type.

**Memory.** Every instance carries a `__dict__`, roughly 100+ bytes on top of the
object itself. With millions of small objects, `__slots__` (Day 36) or
dataclasses with `slots=True` (Day 37) cut memory a lot.

**`getattr` / `setattr` for dynamic code:**

```python
field = "age"
getattr(rex, field)            # same as rex.age
getattr(rex, "color", "n/a")   # default instead of AttributeError
setattr(rex, field, 10)        # same as rex.age = 10
```

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in the class stubs, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | `Dog` with a `bark()` method | 🟢 |
| 2 | `Rectangle` with `area()` and `perimeter()` | 🟢 |
| 3 | `Counter` with `increment()` and `reset()` | 🟢 |
| 4 | `BankAccount` with validation and history | 🟡 |
| 5 | `Student` grade book | 🟡 |
| 6 | `ShoppingCart` | 🟡 |
| 7 | `Stack` with method chaining | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the difference between a class and an object?</b></summary>

A class is a blueprint that defines attributes and methods. An object (instance)
is a concrete thing built from that blueprint, with its own attribute values.
One class can have many instances.
</details>

<details>
<summary><b>Q2. What is <code>self</code>, and is it a keyword?</b></summary>

`self` is the instance a method was called on. `obj.method(x)` becomes
`Class.method(obj, x)`. It is **not** a keyword, just a strong convention, so any
name would work. But always use `self`.
</details>

<details>
<summary><b>Q3. Is <code>__init__</code> a constructor?</b></summary>

Strictly speaking, it's an **initialiser**. `__new__` constructs (allocates) the
object, then `__init__` initialises the already-created instance. People often
loosely call `__init__` the constructor.
</details>

<details>
<summary><b>Q4. Where are methods stored: on the instance or on the class?</b></summary>

On the class (`Dog.__dict__`). Instances store only their data in
`instance.__dict__`. Accessing `obj.method` creates a bound method via the
descriptor protocol, binding the class's function to the instance.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can define a class with `__init__` and methods
- [ ] I can explain what `self` is, using `Dog.bark(rex)`
- [ ] I understand why `b = a` gives two names for ONE object, not a copy
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge and inspected a bound method's `__self__` / `__func__`

---

## 📚 Further reading

- [Python Tutorial - Classes](https://docs.python.org/3/tutorial/classes.html)
- [Data model - objects, values and types](https://docs.python.org/3/reference/datamodel.html#objects-values-and-types)
- [Descriptor HowTo Guide (functions and methods)](https://docs.python.org/3/howto/descriptor.html#functions-and-methods)
- [PEP 8 - naming conventions](https://peps.python.org/pep-0008/#naming-conventions)

---

[⬅️ Day 30](../Day-30-Project-Expense-Tracker/README.md) · [🏠 Course Home](../README.md) · [Day 32 ➡️](../Day-32-Class-and-Static-Methods/README.md)
