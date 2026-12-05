"""
Day 31 - Exercises
==================

How to work through this file
-----------------------------
1. Each exercise gives you a class "stub". Replace every
   `pass  # TODO: write your code here` with real code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Dog
# -----------------------------------------------------------------------------
class Dog:
    """A dog with a name and an age (in years).

    >>> rex = Dog("Rex", 3)
    >>> rex.name, rex.age
    ('Rex', 3)
    >>> rex.bark()
    'Rex says woof!'
    >>> rex.human_years()
    21
    """

    def __init__(self, name, age):
        pass  # TODO: store name and age as attributes

    def bark(self):
        """Return '<name> says woof!'."""
        pass  # TODO: write your code here

    def human_years(self):
        """Return the dog's age multiplied by 7."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Rectangle
# -----------------------------------------------------------------------------
class Rectangle:
    """A rectangle with a width and a height.

    >>> r = Rectangle(3, 4)
    >>> r.area(), r.perimeter(), r.is_square()
    (12, 14, False)
    """

    def __init__(self, width, height):
        pass  # TODO: write your code here

    def area(self):
        pass  # TODO: write your code here

    def perimeter(self):
        pass  # TODO: write your code here

    def is_square(self):
        """Return True if width equals height."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Counter
# -----------------------------------------------------------------------------
class Counter:
    """A counter that starts at `start` (default 0).

    >>> c = Counter()
    >>> c.increment(); c.increment(5); c.value
    6
    >>> c.reset(); c.value
    0
    """

    def __init__(self, start=0):
        pass  # TODO: store the starting value in self.value

    def increment(self, step=1):
        """Add `step` to self.value."""
        pass  # TODO: write your code here

    def reset(self):
        """Set self.value back to 0."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - BankAccount
# -----------------------------------------------------------------------------
class BankAccount:
    """A bank account whose balance can never go negative.

    - self.owner, self.balance (default 0), self.history (a list, starts empty)
    - deposit(amount): amount must be > 0, else raise ValueError.
      Add it, record ("deposit", amount) in history, return the new balance.
    - withdraw(amount): amount must be > 0 AND <= balance, else raise
      ValueError. Subtract it, record ("withdraw", amount), return new balance.

    >>> acc = BankAccount("Ana", 100)
    >>> acc.deposit(50)
    150
    >>> acc.withdraw(30)
    120
    >>> acc.history
    [('deposit', 50), ('withdraw', 30)]
    """

    def __init__(self, owner, balance=0):
        pass  # TODO: write your code here

    def deposit(self, amount):
        pass  # TODO: write your code here

    def withdraw(self, amount):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Student grade book
# -----------------------------------------------------------------------------
class Student:
    """A student with a list of grades (0-100).

    - add_grade(grade): raise ValueError if grade is not between 0 and 100.
    - average(): mean of the grades, or 0.0 if there are none.
    - letter(): "A" for average >= 90, "B" >= 80, "C" >= 70, "D" >= 60, else "F".

    >>> s = Student("Ana")
    >>> s.add_grade(90); s.add_grade(80)
    >>> s.average(), s.letter()
    (85.0, 'B')
    """

    def __init__(self, name):
        pass  # TODO: write your code here

    def add_grade(self, grade):
        pass  # TODO: write your code here

    def average(self):
        pass  # TODO: write your code here

    def letter(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - ShoppingCart
# -----------------------------------------------------------------------------
class ShoppingCart:
    """A shopping cart.

    - add_item(name, price, quantity=1): adding a name that's already in the
      cart increases its quantity (keep the latest price).
    - remove_item(name): remove it completely; return True if it was there,
      False if not.
    - total(): sum of price * quantity, rounded to 2 decimals.
    - item_count(): total number of units (sum of quantities).

    >>> cart = ShoppingCart()
    >>> cart.add_item("apple", 0.5, 4); cart.add_item("bread", 2.25)
    >>> cart.add_item("apple", 0.5, 2)
    >>> cart.item_count(), cart.total()
    (7, 5.25)
    """

    def __init__(self):
        pass  # TODO: write your code here (hint: a dict works well)

    def add_item(self, name, price, quantity=1):
        pass  # TODO: write your code here

    def remove_item(self, name):
        pass  # TODO: write your code here

    def total(self):
        pass  # TODO: write your code here

    def item_count(self):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Stack with method chaining
# -----------------------------------------------------------------------------
class Stack:
    """A last-in, first-out stack.

    - push(item): add item on top and RETURN self (so calls can be chained).
    - pop(): remove and return the top item; on an empty stack raise
      IndexError("pop from empty stack").
    - peek(): return the top item without removing it; on an empty stack raise
      IndexError("peek at empty stack").
    - is_empty() -> bool, size() -> int
    Two Stack objects must never share their items.

    >>> s = Stack()
    >>> s.push(1).push(2).push(3).size()
    3
    >>> s.pop(), s.peek()
    (3, 2)
    """

    def __init__(self):
        pass  # TODO: write your code here

    def push(self, item):
        pass  # TODO: write your code here

    def pop(self):
        pass  # TODO: write your code here

    def peek(self):
        pass  # TODO: write your code here

    def is_empty(self):
        pass  # TODO: write your code here

    def size(self):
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
    print("Day 31 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
