"""
Day 31 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Dog
# -----------------------------------------------------------------------------
class Dog:
    """A dog with a name and an age (in years)."""

    def __init__(self, name, age):
        # Store the arguments on self so EVERY method can reach them later.
        # Without "self." they'd be local variables that vanish when __init__ ends.
        self.name = name
        self.age = age

    def bark(self):
        # self.name is THIS dog's name - Rex for rex, Bo for bo.
        return f"{self.name} says woof!"

    def human_years(self):
        return self.age * 7


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Rectangle
# -----------------------------------------------------------------------------
class Rectangle:
    """A rectangle with a width and a height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        # A comparison already IS a bool - no need for "if ...: return True".
        return self.width == self.height

    # PRO VERSION: area/perimeter are really *values* derived from the data, not
    # actions. On Day 36 you'll turn them into properties so you can write
    # r.area instead of r.area().


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Counter
# -----------------------------------------------------------------------------
class Counter:
    """A counter that starts at `start` (default 0)."""

    def __init__(self, start=0):
        self.value = start

    def increment(self, step=1):
        # += reads self.value, adds step, and stores the result back ON the object.
        self.value += step

    def reset(self):
        self.value = 0


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - BankAccount
# -----------------------------------------------------------------------------
class BankAccount:
    """A bank account whose balance can never go negative."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        # GOTCHA: create the list INSIDE __init__ so each account gets its own.
        #         (A list defined at class level would be shared by ALL accounts -
        #         you'll see why on Day 32.)
        self.history = []

    def deposit(self, amount):
        # Validate FIRST, change state SECOND. If we raise, nothing has changed.
        if amount <= 0:
            raise ValueError(f"deposit must be positive, got {amount}")
        self.balance += amount
        self.history.append(("deposit", amount))
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError(f"withdrawal must be positive, got {amount}")
        if amount > self.balance:
            raise ValueError(f"insufficient funds: balance {self.balance}, requested {amount}")
        self.balance -= amount
        self.history.append(("withdraw", amount))
        return self.balance

    # PRO VERSION: nothing stops outside code doing `acc.balance = -999`.
    # Day 36 shows how a read-only `balance` property closes that hole.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Student grade book
# -----------------------------------------------------------------------------
class Student:
    """A student with a list of grades (0-100)."""

    # Grade boundaries as data, checked from highest to lowest.
    # PRO TIP: a table like this is easier to change than a chain of if/elif.
    _LETTERS = [(90, "A"), (80, "B"), (70, "C"), (60, "D")]

    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        # Chained comparison: 0 <= grade <= 100 means "0 <= grade and grade <= 100".
        if not 0 <= grade <= 100:
            raise ValueError(f"grade must be between 0 and 100, got {grade}")
        self.grades.append(grade)

    def average(self):
        if not self.grades:            # an empty list is "falsy"
            return 0.0                 # avoid ZeroDivisionError
        return sum(self.grades) / len(self.grades)

    def letter(self):
        avg = self.average()           # methods can call other methods via self
        for minimum, letter in self._LETTERS:
            if avg >= minimum:
                return letter
        return "F"

    # PRO VERSION: for big tables, the bisect module finds the bracket in
    # O(log n):  "FDCBA"[bisect.bisect([60, 70, 80, 90], avg)]


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - ShoppingCart
# -----------------------------------------------------------------------------
class ShoppingCart:
    """A shopping cart storing {name: {"price": ..., "quantity": ...}}."""

    def __init__(self):
        # A dict keyed by item name makes "is it already in the cart?" instant.
        self.items = {}

    def add_item(self, name, price, quantity=1):
        if name in self.items:
            self.items[name]["quantity"] += quantity
            self.items[name]["price"] = price     # keep the latest price
        else:
            self.items[name] = {"price": price, "quantity": quantity}

    def remove_item(self, name):
        # dict.pop(key, default) removes and returns, or returns the default.
        return self.items.pop(name, None) is not None

    def total(self):
        return round(sum(item["price"] * item["quantity"] for item in self.items.values()), 2)

    def item_count(self):
        return sum(item["quantity"] for item in self.items.values())


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Stack with method chaining
# -----------------------------------------------------------------------------
class Stack:
    """A last-in, first-out stack backed by a list."""

    def __init__(self):
        # The END of a Python list is the top of the stack: append() and pop()
        # at the end are O(1). Popping from the FRONT would be O(n).
        self._items = []

    def push(self, item):
        self._items.append(item)
        # Returning self is what makes chaining work:
        #   s.push(1).push(2)  ->  (s.push(1)).push(2)  ->  s.push(2)
        return self

    def pop(self):
        if not self._items:
            # Raise a clear, specific error instead of list.pop()'s generic one.
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("peek at empty stack")
        return self._items[-1]          # -1 = last item, without removing it

    def is_empty(self):
        return not self._items

    def size(self):
        return len(self._items)

    # PRO TIP: the leading underscore in _items says "internal - please use the
    # methods". It's a convention, not enforcement (Day 36 covers this).
    # PRO VERSION: implementing __len__ and __bool__ (Day 35) lets callers write
    # len(stack) and `if stack:` like with built-in containers.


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


def _raises(exception_type, func, *args):
    """True if calling func(*args) raises exception_type."""
    try:
        func(*args)
    except exception_type:
        return True
    return False


def _test_ex1():
    rex = Dog("Rex", 3)
    assert getattr(rex, "name", None) == "Rex", "Dog('Rex', 3).name should be 'Rex'"
    assert getattr(rex, "age", None) == 3, "Dog('Rex', 3).age should be 3"
    assert rex.bark() == "Rex says woof!", f"bark() should return 'Rex says woof!', got {rex.bark()!r}"
    assert rex.human_years() == 21, f"human_years() should be 21 for age 3, got {rex.human_years()!r}"
    assert Dog("Bo", 1).bark() == "Bo says woof!", "bark() must use the dog's own name"


def _test_ex2():
    r = Rectangle(3, 4)
    assert r.area() == 12, f"Rectangle(3, 4).area() should be 12, got {r.area()!r}"
    assert r.perimeter() == 14, f"Rectangle(3, 4).perimeter() should be 14, got {r.perimeter()!r}"
    assert r.is_square() is False, "Rectangle(3, 4).is_square() should be False"
    assert Rectangle(5, 5).is_square() is True, "Rectangle(5, 5).is_square() should be True"


def _test_ex3():
    c = Counter()
    assert getattr(c, "value", None) == 0, "a new Counter() should have value 0"
    c.increment()
    c.increment(5)
    assert c.value == 6, f"after increment() and increment(5), value should be 6, got {c.value!r}"
    c.reset()
    assert c.value == 0, "reset() should set value back to 0"
    assert Counter(10).value == 10, "Counter(10) should start at 10"


def _test_ex4():
    acc = BankAccount("Ana", 100)
    assert acc.deposit(50) == 150, "deposit(50) on 100 should return 150"
    assert acc.withdraw(30) == 120, "withdraw(30) on 150 should return 120"
    assert acc.history == [("deposit", 50), ("withdraw", 30)], f"history is wrong: {acc.history!r}"
    assert _raises(ValueError, acc.withdraw, 1000), "withdrawing more than the balance should raise ValueError"
    assert _raises(ValueError, acc.deposit, 0), "deposit(0) should raise ValueError"
    assert _raises(ValueError, acc.withdraw, -5), "withdraw(-5) should raise ValueError"
    assert acc.balance == 120, "a refused withdrawal must not change the balance"
    other = BankAccount("Bo")
    assert other.balance == 0 and other.history == [], "each account needs its OWN history list"


def _test_ex5():
    s = Student("Ana")
    assert s.average() == 0.0, "average() with no grades should be 0.0"
    s.add_grade(90)
    s.add_grade(80)
    assert s.average() == 85.0, f"average of 90 and 80 should be 85.0, got {s.average()!r}"
    assert s.letter() == "B", f"letter() for 85 should be 'B', got {s.letter()!r}"
    assert _raises(ValueError, s.add_grade, 101), "add_grade(101) should raise ValueError"
    assert _raises(ValueError, s.add_grade, -1), "add_grade(-1) should raise ValueError"
    top = Student("Top")
    top.add_grade(95)
    assert top.letter() == "A", "95 should be an 'A'"
    low = Student("Low")
    low.add_grade(59)
    assert low.letter() == "F", "59 should be an 'F'"


def _test_ex6():
    cart = ShoppingCart()
    cart.add_item("apple", 0.5, 4)
    cart.add_item("bread", 2.25)
    cart.add_item("apple", 0.5, 2)
    assert cart.item_count() == 7, f"item_count() should be 7, got {cart.item_count()!r}"
    assert cart.total() == 5.25, f"total() should be 5.25, got {cart.total()!r}"
    assert cart.remove_item("bread") is True, "remove_item('bread') should return True"
    assert cart.remove_item("bread") is False, "removing a missing item should return False"
    assert cart.total() == 3.0, f"after removing bread, total() should be 3.0, got {cart.total()!r}"
    assert ShoppingCart().item_count() == 0, "a new cart must be empty"


def _test_ex7():
    s = Stack()
    assert s.is_empty() is True, "a new Stack should be empty"
    result = s.push(1)
    assert result is s, "push() should return the stack itself (self) for chaining"
    s.push(2).push(3)
    assert s.size() == 3, f"size() should be 3, got {s.size()!r}"
    assert s.pop() == 3, "pop() should return the LAST pushed item"
    assert s.peek() == 2, "peek() should return the top item without removing it"
    assert s.size() == 2, "peek() must not remove the item"
    other = Stack()
    assert other.is_empty(), "two stacks must not share items"
    try:
        other.pop()
        assert False, "pop() on an empty stack should raise IndexError"
    except IndexError as error:
        assert str(error) == "pop from empty stack", f"wrong message: {error}"
    assert _raises(IndexError, other.peek), "peek() on an empty stack should raise IndexError"


if __name__ == "__main__":
    print("Day 31 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Dog", _test_ex1),
        _check("Exercise 2 - Rectangle", _test_ex2),
        _check("Exercise 3 - Counter", _test_ex3),
        _check("Exercise 4 - BankAccount", _test_ex4),
        _check("Exercise 5 - Student", _test_ex5),
        _check("Exercise 6 - ShoppingCart", _test_ex6),
        _check("Exercise 7 - Stack", _test_ex7),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
