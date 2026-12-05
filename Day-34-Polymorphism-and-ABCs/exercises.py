"""
Day 34 - Exercises
==================

How to work through this file
-----------------------------
1. Replace every `pass  # TODO: write your code here` with real code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

from abc import ABC, abstractmethod
from collections.abc import Sequence
from functools import singledispatch


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Duck typing
# Write two unrelated classes (no shared parent!) and one function that works
# with both.
# -----------------------------------------------------------------------------
class Sheep:
    def speak(self):
        """Return 'Baa'."""
        pass  # TODO: write your code here


class Robot:
    def speak(self):
        """Return 'Beep'."""
        pass  # TODO: write your code here


def make_them_speak(things):
    """Return a list with the result of .speak() for every object in `things`.

    >>> make_them_speak([Sheep(), Robot()])
    ['Baa', 'Beep']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Polymorphic tickets
# Each ticket type calculates its price differently. checkout() must work for
# ANY of them without checking types.
# -----------------------------------------------------------------------------
class RegularTicket:
    def __init__(self, base):
        self.base = base

    def price(self):
        """The full base price."""
        pass  # TODO: write your code here


class StudentTicket:
    def __init__(self, base):
        self.base = base

    def price(self):
        """30% off the base price, rounded to 2 decimals."""
        pass  # TODO: write your code here


class VipTicket:
    def __init__(self, base):
        self.base = base

    def price(self):
        """Double the base price plus a 5.00 lounge fee."""
        pass  # TODO: write your code here


def checkout(tickets):
    """Return the total price of all tickets, rounded to 2 decimals.

    >>> checkout([RegularTicket(10), StudentTicket(10), VipTicket(10)])
    42.0
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - An abstract base class
# 1. Turn PaymentMethod into an ABC, and make pay() an abstract method.
#    (You'll need to change the class line and add a decorator.)
# 2. receipt(amount) returns 'Receipt: ' + whatever self.pay(amount) returns.
# 3. Implement CreditCard and PayPal.
# -----------------------------------------------------------------------------
class PaymentMethod:  # TODO: make this an abstract base class
    def pay(self, amount):  # TODO: make this an abstract method
        """Charge `amount` and return a description string."""

    def receipt(self, amount):
        pass  # TODO: write your code here


class CreditCard(PaymentMethod):
    def __init__(self, last4):
        self.last4 = last4

    def pay(self, amount):
        """Return 'Paid 20.00 with card ending 1234' (amount with 2 decimals)."""
        pass  # TODO: write your code here


class PayPal(PaymentMethod):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        """Return 'Paid 20.00 via PayPal (ana@example.com)'."""
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - EAFP done right
# -----------------------------------------------------------------------------
def safe_speak(thing):
    """Return thing.speak(), or '(silent)' if `thing` has no speak attribute.

    Use EAFP (try/except AttributeError) - but keep the try block SMALL:
    if speak() itself has a bug that raises AttributeError, that error must
    NOT be hidden - let it propagate.
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Template method: notifiers
# -----------------------------------------------------------------------------
class Notifier(ABC):
    """notify() is the TEMPLATE: it formats, then sends. Subclasses fill in steps.

    - format(message): default = message with surrounding spaces stripped
    - send(text): ABSTRACT - each notifier sends differently
    - notify(message): return self.send(self.format(message))
    """

    def format(self, message):
        pass  # TODO: write your code here

    @abstractmethod
    def send(self, text):
        """Send the text and return a description of what was sent."""

    def notify(self, message):
        pass  # TODO: write your code here


class EmailNotifier(Notifier):
    def __init__(self, address):
        self.address = address

    def send(self, text):
        """Return 'EMAIL to <address>: <text>'."""
        pass  # TODO: write your code here


class SMSNotifier(Notifier):
    def __init__(self, number):
        self.number = number

    def format(self, message):
        """Like the default format, but cut to at most 20 characters.
        (Hint: reuse the parent's format with super().)"""
        pass  # TODO: write your code here

    def send(self, text):
        """Return 'SMS to <number>: <text>'."""
        pass  # TODO: write your code here


def notify_all(notifiers, message):
    """Call notify(message) on every notifier and return the list of results."""
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A Sequence that gets methods for free
# -----------------------------------------------------------------------------
class EvenNumbers(Sequence):
    """The even numbers 0, 2, 4, ... below `limit`, computed on the fly
    (don't build a list!).

    Implement only __len__ and __getitem__ (integer indexes, including
    negative ones). An out-of-range index must raise IndexError - that's what
    makes for-loops, `in`, index(), count() and reversed() work for free.

    >>> evens = EvenNumbers(10)
    >>> len(evens), evens[1], evens[-1], list(evens)
    (5, 2, 8, [0, 2, 4, 6, 8])
    """

    def __init__(self, limit):
        self.limit = limit

    def __len__(self):
        pass  # TODO: write your code here

    def __getitem__(self, index):
        pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Structural ABC with __subclasshook__
# -----------------------------------------------------------------------------
class HasArea(ABC):
    """isinstance(obj, HasArea) should be True for ANY object whose class (or
    one of its parents) defines an `area` method - no inheritance needed.

    Implement __subclasshook__ as a classmethod:
      - only apply the structural check when cls is HasArea itself
      - return True if some class in C.__mro__ has 'area' in its __dict__
      - otherwise return NotImplemented
    """

    # TODO: add the __subclasshook__ classmethod here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - functools.singledispatch
# -----------------------------------------------------------------------------
# Turn describe() into a single-dispatch function (decorate it with
# @singledispatch) and register implementations so that:
#     describe(5)            -> 'int: 5'
#     describe(True)         -> 'bool: True'      (careful: bool is a subclass of int!)
#     describe(2.5)          -> 'float: 2.50'
#     describe("hey")        -> 'str of length 3'
#     describe([1, 2])       -> 'list of 2 items'
#     describe({"b": 1, "a": 2}) -> 'dict with keys: a, b'   (sorted keys)
#     describe(None)         -> 'unknown: NoneType'          (the default)
# -----------------------------------------------------------------------------
def describe(value):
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
    try:
        func(*args)
    except exception_type:
        return True
    return False


def _test_ex1():
    class Cow:
        def speak(self):
            return "Moo"

    result = make_them_speak([Sheep(), Robot(), Cow()])
    assert result == ["Baa", "Beep", "Moo"], f"expected ['Baa', 'Beep', 'Moo'], got {result!r}"
    assert make_them_speak([]) == [], "an empty list should give []"


def _test_ex2():
    assert RegularTicket(10).price() == 10, "RegularTicket(10).price() should be 10"
    assert StudentTicket(10).price() == 7.0, "StudentTicket(10).price() should be 7.0"
    assert VipTicket(10).price() == 25, "VipTicket(10).price() should be 25"
    total = checkout([RegularTicket(10), StudentTicket(10), VipTicket(10)])
    assert total == 42.0, f"checkout(...) should be 42.0, got {total!r}"
    assert StudentTicket(9.99).price() == 6.99, "StudentTicket(9.99).price() should round to 6.99"


def _test_ex3():
    assert _raises(TypeError, PaymentMethod), "PaymentMethod() should raise TypeError (make it an ABC)"

    class Incomplete(PaymentMethod):
        pass

    assert _raises(TypeError, Incomplete), "a subclass without pay() must not be instantiable (@abstractmethod)"
    card = CreditCard("1234")
    assert card.pay(20) == "Paid 20.00 with card ending 1234", f"card.pay(20) -> {card.pay(20)!r}"
    assert card.receipt(20) == "Receipt: Paid 20.00 with card ending 1234", f"receipt -> {card.receipt(20)!r}"
    paypal = PayPal("ana@example.com")
    assert paypal.receipt(5.5) == "Receipt: Paid 5.50 via PayPal (ana@example.com)", "PayPal receipt is wrong"


def _test_ex4():
    class Talker:
        def speak(self):
            return "hi"

    class Mute:
        pass

    class Buggy:
        def speak(self):
            return self.missing_attribute      # a bug inside speak()

    assert safe_speak(Talker()) == "hi", "safe_speak should return the result of speak()"
    assert safe_speak(Mute()) == "(silent)", "objects without speak -> '(silent)'"
    assert safe_speak(42) == "(silent)", "safe_speak(42) -> '(silent)'"
    try:
        result = safe_speak(Buggy())
    except AttributeError:
        return
    assert False, f"a bug INSIDE speak() must propagate, but safe_speak returned {result!r}"


def _test_ex5():
    email = EmailNotifier("ana@example.com")
    assert email.notify("  Server is down  ") == "EMAIL to ana@example.com: Server is down", \
        f"email.notify -> {email.notify('  Server is down  ')!r}"
    sms = SMSNotifier("555-0100")
    assert sms.notify("  This message is definitely too long  ") == "SMS to 555-0100: This message is defi", \
        f"sms.notify -> {sms.notify('  This message is definitely too long  ')!r}"
    results = notify_all([email, sms], "hi")
    assert results == ["EMAIL to ana@example.com: hi", "SMS to 555-0100: hi"], f"notify_all -> {results!r}"
    assert _raises(TypeError, Notifier), "Notifier itself must stay abstract"


def _test_ex6():
    evens = EvenNumbers(10)
    assert len(evens) == 5, f"len(EvenNumbers(10)) should be 5, got {len(evens)!r}"
    assert evens[0] == 0 and evens[1] == 2 and evens[-1] == 8, "indexing (incl. negative) is wrong"
    assert _raises(IndexError, evens.__getitem__, 5), "evens[5] should raise IndexError"
    assert _raises(IndexError, evens.__getitem__, -6), "evens[-6] should raise IndexError"
    assert list(evens) == [0, 2, 4, 6, 8], f"list(evens) -> {list(evens)!r}"
    assert 6 in evens and 7 not in evens, "'in' should work"
    assert evens.index(6) == 3 and list(reversed(evens)) == [8, 6, 4, 2, 0], "index()/reversed() should work"
    assert len(EvenNumbers(9)) == 5 and len(EvenNumbers(0)) == 0, "len for odd limit / zero is wrong"


def _test_ex7():
    class Square:
        def area(self):
            return 4

    class BigSquare(Square):
        pass

    class Blob:
        pass

    assert isinstance(Square(), HasArea), "Square has area() -> should be a HasArea"
    assert isinstance(BigSquare(), HasArea), "inherited area() counts too"
    assert not isinstance(Blob(), HasArea), "Blob has no area() -> not a HasArea"
    assert not isinstance(5, HasArea), "5 is not a HasArea"

    class Special(HasArea):
        pass

    assert not issubclass(Square, Special), "the structural check must only apply to HasArea itself"


def _test_ex8():
    assert hasattr(describe, "register"), "decorate describe with @singledispatch"
    cases = [
        (5, "int: 5"),
        (True, "bool: True"),
        (2.5, "float: 2.50"),
        ("hey", "str of length 3"),
        ([1, 2], "list of 2 items"),
        ({"b": 1, "a": 2}, "dict with keys: a, b"),
        (None, "unknown: NoneType"),
    ]
    for value, expected in cases:
        got = describe(value)
        assert got == expected, f"describe({value!r}) should be {expected!r}, got {got!r}"


if __name__ == "__main__":
    print("Day 34 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Duck typing", _test_ex1),
        _check("Exercise 2 - Polymorphic tickets", _test_ex2),
        _check("Exercise 3 - PaymentMethod ABC", _test_ex3),
        _check("Exercise 4 - EAFP safe_speak", _test_ex4),
        _check("Exercise 5 - Template method", _test_ex5),
        _check("Exercise 6 - EvenNumbers sequence", _test_ex6),
        _check("Exercise 7 - __subclasshook__", _test_ex7),
        _check("Exercise 8 - singledispatch", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
