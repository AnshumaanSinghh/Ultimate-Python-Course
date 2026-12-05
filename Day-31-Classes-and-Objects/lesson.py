"""
Day 31 - Classes & Objects
==========================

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
# 1. WHY CLASSES? (THE PROBLEM WITH LOOSE DICTS)
# =============================================================================
print("=" * 60)
print("1. Why classes?")
print("=" * 60)

# Before OOP: data in a dict, behaviour in separate functions.
dog_dict = {"name": "Rex", "age": 3}


def dog_bark(dog):
    return f"{dog['name']} says woof!"


print(dog_bark(dog_dict))
# This works, but:
#   - nothing ties dog_bark() to dogs - you could pass it ANY dict
#   - a typo like dog_dict["nmae"] is only discovered when the code runs
#   - every new "dog function" floats around separately
# A CLASS bundles the data and the functions that use it into one new TYPE.

# NOTE: You've been using objects since Day 1! A string is an object of the
#       class str, and .upper() is a METHOD defined on that class.
greeting = "hello"
print(type(greeting), greeting.upper())   # <class 'str'> HELLO


# =============================================================================
# 2. DEFINING A CLASS AND CREATING OBJECTS
# =============================================================================
print()
print("=" * 60)
print("2. Defining a class and creating objects")
print("=" * 60)


class Dog:
    """A dog with a name and an age.  (A docstring for the class.)"""

    # __init__ runs automatically every time a new Dog is created.
    # NOTE: "dunder" = Double UNDERscore. __init__ is said "dunder init".
    def __init__(self, name, age):
        # self is the brand-new object being set up.
        # self.name = name  stores the value ON this object as an ATTRIBUTE.
        self.name = name
        self.age = age

    # A METHOD is a function defined inside a class.
    # Its first parameter is always self - the object it was called on.
    def bark(self):
        return f"{self.name} says woof!"

    def birthday(self):
        # Methods can CHANGE the object's attributes.
        self.age += 1
        return f"Happy birthday {self.name}! Now {self.age}."


# Calling the class like a function creates an OBJECT (an "instance").
rex = Dog("Rex", 3)          # Python creates an object, then calls __init__(obj, "Rex", 3)
bella = Dog("Bella", 5)

print(rex.name, rex.age)     # Rex 3      <- dot notation reads attributes
print(bella.name, bella.age) # Bella 5
print(rex.bark())            # Rex says woof!
print(bella.bark())          # Bella says woof!
print(rex.birthday())        # Happy birthday Rex! Now 4.

# PRO TIP: PEP 8 says class names use CapWords (Dog, BankAccount), while
#          functions, methods and attributes use snake_case (bark, account_id).


# =============================================================================
# 3. WHAT IS self?
# =============================================================================
print()
print("=" * 60)
print("3. What is self?")
print("=" * 60)

# These two lines do EXACTLY the same thing:
print(rex.bark())        # the normal way
print(Dog.bark(rex))     # what Python actually does behind the scenes
# So inside bark(), self IS rex. When bella.bark() runs, self IS bella.
# That's how ONE method definition serves EVERY dog.

# GOTCHA: forgetting self in the def line:
#     def bark():            # wrong
# then rex.bark() fails with:
#     TypeError: bark() takes 0 positional arguments but 1 was given
# The "1 given" is rex itself, passed automatically as self.


# =============================================================================
# 4. ATTRIBUTES: READING, CHANGING, ADDING
# =============================================================================
print()
print("=" * 60)
print("4. Attributes")
print("=" * 60)

rex.age = 10                 # change an attribute directly
print("rex.age:", rex.age)   # 10
print("bella.age:", bella.age)   # 5  <- each object has its OWN attributes

# You CAN add brand-new attributes to one object at any time...
rex.favourite_toy = "ball"
print("rex has favourite_toy?", hasattr(rex, "favourite_toy"))     # True
print("bella has favourite_toy?", hasattr(bella, "favourite_toy")) # False
# GOTCHA: ...but that makes objects of the same class have different shapes,
#         which leads to AttributeErrors later. Define ALL attributes in __init__
#         (use None as a placeholder if there's no value yet).

try:
    print(bella.favourite_toy)
except AttributeError as error:
    print("AttributeError:", error)   # 'Dog' object has no attribute 'favourite_toy'


# =============================================================================
# 5. OBJECTS THAT REMEMBER STATE
# =============================================================================
print()
print("=" * 60)
print("5. Objects that remember state")
print("=" * 60)


class BankAccount:
    """A simple account whose balance can never go negative."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.history = []          # every object gets its OWN new list

    def deposit(self, amount):
        if amount <= 0:
            # Methods protect the object's data: invalid changes are refused.
            raise ValueError("deposit must be positive")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError(f"insufficient funds: balance is {self.balance}")
        self.balance -= amount
        self.history.append(("withdraw", amount))


account = BankAccount("Ana", 100)
account.deposit(50)
account.withdraw(30)
print(account.owner, "has", account.balance)     # Ana has 120
print("history:", account.history)

try:
    account.withdraw(1000)
except ValueError as error:
    print("Refused:", error)                     # the balance stays valid
print("balance is still", account.balance)       # 120

# NOTE: This is the big win of OOP - the rules ("never negative") live INSIDE
#       the class, so every piece of code that uses an account gets them free.


# =============================================================================
# 6. OBJECTS ARE INDEPENDENT - BUT VARIABLES ARE JUST NAMES
# =============================================================================
print()
print("=" * 60)
print("6. Independence and identity")
print("=" * 60)

a = BankAccount("A")
b = BankAccount("B")
a.deposit(10)
print("a:", a.balance, "| b:", b.balance)   # a: 10 | b: 0 -> separate objects

c = a                     # GOTCHA: NOT a copy! c is a second NAME for the same object
c.deposit(5)
print("a after c.deposit(5):", a.balance)   # 15
print("c is a:", c is a)                    # True  - same object
print("b is a:", b is a)                    # False - different objects

# Every object has a unique identity number while it's alive:
print("id(a) == id(c):", id(a) == id(c))    # True


# =============================================================================
# 7. INSPECTING OBJECTS
# =============================================================================
print()
print("=" * 60)
print("7. Inspecting objects")
print("=" * 60)

print("type(rex):", type(rex))                        # <class '__main__.Dog'>
print("isinstance(rex, Dog):", isinstance(rex, Dog))  # True
print("isinstance(rex, str):", isinstance(rex, str))  # False
print("vars(rex):", vars(rex))      # the object's attributes as a dict
print("callable(rex.bark):", callable(rex.bark))      # True - it's a method

# Printing an object shows its class and memory address by default.
# (We'll make this pretty with __repr__ / __str__ on Day 35.)
print("print(rex) ->", "<__main__.Dog object at 0x...>")

# getattr / setattr read and write attributes whose NAME is in a variable.
field = "name"
print("getattr(rex, 'name'):", getattr(rex, field))           # Rex
print("getattr with default:", getattr(rex, "color", "n/a"))  # n/a (no error)
setattr(rex, "age", 4)
print("after setattr, rex.age =", rex.age)                    # 4


# =============================================================================
# 8. A LIST OF OBJECTS
# =============================================================================
print()
print("=" * 60)
print("8. Working with many objects")
print("=" * 60)

pack = [Dog("Rex", 4), Dog("Bella", 5), Dog("Max", 2)]

for dog in pack:                       # loop over objects like any other values
    print(" -", dog.bark())

oldest = max(pack, key=lambda dog: dog.age)        # key functions work on attributes
print("Oldest:", oldest.name)                      # Bella
names = [dog.name for dog in pack if dog.age >= 4] # comprehensions too
print("4 and older:", names)                       # ['Rex', 'Bella']


# =============================================================================
# 9. PRO CORNER - WHAT REALLY HAPPENS
# =============================================================================
print()
print("=" * 60)
print("9. Pro corner")
print("=" * 60)

# PRO TIP: attributes live in a per-instance dict...
print("rex.__dict__:", rex.__dict__)
# ...while METHODS live once, on the class, shared by every instance.
print("'bark' in rex.__dict__:", "bark" in rex.__dict__)   # False
print("'bark' in Dog.__dict__:", "bark" in Dog.__dict__)   # True

# PRO TIP: rex.bark creates a BOUND METHOD: the function + the instance glued
#          together. That's how self gets filled in automatically.
bound = rex.bark
print("bound.__self__ is rex:", bound.__self__ is rex)          # True
print("bound.__func__ is Dog.bark:", bound.__func__ is Dog.bark)  # True
print("rex.bark is rex.bark:", rex.bark is rex.bark)            # False - new each time!
print("Same as calling bound():", bound())

# PRO TIP: a bound method can be stored and called later - handy for callbacks.
actions = [rex.bark, bella.bark]
print("callbacks:", [action() for action in actions])

# PRO TIP: object creation = __new__ (allocate) + __init__ (initialise).
#          Calling them by hand shows the two steps:
blank = Dog.__new__(Dog)         # an object with NO attributes yet
print("after __new__:", vars(blank))           # {}
Dog.__init__(blank, "Manual", 1)
print("after __init__:", vars(blank))          # {'name': 'Manual', 'age': 1}

# PRO TIP: classes are objects too - their type is `type`. You can even build
#          one at runtime. (This is what the class statement does for you.)
Cat = type("Cat", (), {"sound": "meow", "speak": lambda self: f"The cat says {self.sound}"})
print("type(Dog):", type(Dog))           # <class 'type'>
print("dynamic class:", Cat().speak())   # The cat says meow


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- A class is a blueprint; objects (instances) are built from it")
print("- __init__ sets up each new object's attributes")
print("- self is the object a method was called on: obj.m() == Class.m(obj)")
print("- Methods bundle behaviour with data and can protect it (validation)")
print("- b = a makes a second NAME, not a copy")
print("\nNext up: Day 32 - Class & Static Methods.")
