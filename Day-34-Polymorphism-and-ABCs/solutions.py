"""
Day 34 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

from abc import ABC, abstractmethod
from collections.abc import Sequence
from functools import singledispatch


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Duck typing
# -----------------------------------------------------------------------------
class Sheep:
    def speak(self):
        return "Baa"


class Robot:
    def speak(self):
        return "Beep"


def make_them_speak(things):
    # No isinstance checks: anything with .speak() works - even classes written
    # long after this function (like the Cow in the self-check).
    return [thing.speak() for thing in things]


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Polymorphic tickets
# -----------------------------------------------------------------------------
class RegularTicket:
    def __init__(self, base):
        self.base = base

    def price(self):
        return self.base


class StudentTicket:
    def __init__(self, base):
        self.base = base

    def price(self):
        return round(self.base * 0.7, 2)


class VipTicket:
    def __init__(self, base):
        self.base = base

    def price(self):
        return self.base * 2 + 5


def checkout(tickets):
    # Each ticket knows its own pricing rule. Adding a "SeniorTicket" tomorrow
    # needs a new class - but ZERO changes here. That's the payoff of
    # polymorphism (the "open/closed principle": open to extension, closed to
    # modification).
    return round(sum(ticket.price() for ticket in tickets), 2)


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - An abstract base class
# -----------------------------------------------------------------------------
class PaymentMethod(ABC):           # inheriting from ABC enables @abstractmethod
    @abstractmethod
    def pay(self, amount):
        """Charge `amount` and return a description string."""

    def receipt(self, amount):
        # A CONCRETE method built on the abstract one. Every payment method
        # gets receipts for free, formatted the same way.
        return f"Receipt: {self.pay(amount)}"


class CreditCard(PaymentMethod):
    def __init__(self, last4):
        self.last4 = last4

    def pay(self, amount):
        return f"Paid {amount:.2f} with card ending {self.last4}"


class PayPal(PaymentMethod):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        return f"Paid {amount:.2f} via PayPal ({self.email})"


# GOTCHA: @abstractmethod WITHOUT inheriting from ABC does nothing at all -
# the class would still be instantiable.


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - EAFP done right
# -----------------------------------------------------------------------------
def safe_speak(thing):
    try:
        speak = thing.speak        # ONLY the attribute lookup is inside try
    except AttributeError:
        return "(silent)"
    return speak()                 # called OUTSIDE try: its bugs propagate

    # GOTCHA: the "obvious" version hides bugs:
    #     try:
    #         return thing.speak()
    #     except AttributeError:
    #         return "(silent)"
    # If speak() has a typo like self.nmae, you'd get "(silent)" instead of an
    # error - a bug that's very hard to find.
    # PRO VERSION: getattr with a default is also clean here:
    #     speak = getattr(thing, "speak", None)
    #     return speak() if speak is not None else "(silent)"


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Template method: notifiers
# -----------------------------------------------------------------------------
class Notifier(ABC):
    def format(self, message):
        return message.strip()

    @abstractmethod
    def send(self, text):
        """Send the text and return a description of what was sent."""

    def notify(self, message):
        # The TEMPLATE METHOD fixes the order of the steps. Subclasses customise
        # the steps (format/send) but never the overall algorithm.
        return self.send(self.format(message))


class EmailNotifier(Notifier):
    def __init__(self, address):
        self.address = address

    def send(self, text):
        return f"EMAIL to {self.address}: {text}"


class SMSNotifier(Notifier):
    def __init__(self, number):
        self.number = number

    def format(self, message):
        # Reuse the default cleaning, then add the SMS-specific rule.
        return super().format(message)[:20]

    def send(self, text):
        return f"SMS to {self.number}: {text}"


def notify_all(notifiers, message):
    return [notifier.notify(message) for notifier in notifiers]


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - A Sequence that gets methods for free
# -----------------------------------------------------------------------------
class EvenNumbers(Sequence):
    def __init__(self, limit):
        self.limit = limit

    def __len__(self):
        # Evens below limit: 0, 2, ..., so there are ceil(limit / 2) of them.
        # (limit + 1) // 2 is integer ceiling division for non-negative limits.
        return max(0, (self.limit + 1) // 2)

    def __getitem__(self, index):
        length = len(self)
        if index < 0:
            index += length            # -1 -> last item, like real sequences
        if not 0 <= index < length:
            # Raising IndexError is ESSENTIAL: Sequence's free __iter__ keeps
            # asking for items 0, 1, 2... until it sees IndexError.
            raise IndexError("EvenNumbers index out of range")
        return index * 2

    # PRO TIP: the mixin methods are generic, so they're O(n). Sequence.__contains__
    # scans every item. Override it for an O(1) answer when you can:
    def __contains__(self, value):
        return isinstance(value, int) and value % 2 == 0 and 0 <= value < self.limit

    # PRO VERSION: real code would just use range(0, limit, 2), which already is
    # a lazy Sequence with O(1) `in`, slicing and more.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Structural ABC with __subclasshook__
# -----------------------------------------------------------------------------
class HasArea(ABC):
    @classmethod
    def __subclasshook__(cls, C):
        # Only HasArea itself is structural. Subclasses like Special fall back to
        # normal rules - otherwise every class with area() would "be" a Special.
        if cls is HasArea:
            # Walk the MRO so inherited area() methods count too.
            if any("area" in klass.__dict__ for klass in C.__mro__):
                return True
        # NotImplemented means "I have no opinion - use the normal
        # inheritance/registration rules". Returning False would forbid even
        # real subclasses.
        return NotImplemented

    # PRO TIP: this is exactly how collections.abc.Iterable recognises any class
    # with __iter__. Results are cached by ABCMeta, so checks stay fast.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - functools.singledispatch
# -----------------------------------------------------------------------------
@singledispatch
def describe(value):
    # The base function is the DEFAULT for types with no registration.
    return f"unknown: {type(value).__name__}"


@describe.register
def _(value: int):                 # the type annotation chooses the type
    return f"int: {value}"


@describe.register
def _(value: bool):
    # bool is a subclass of int. singledispatch picks the MOST SPECIFIC match
    # in the MRO, so registering bool separately overrides the int version.
    return f"bool: {value}"


@describe.register
def _(value: float):
    return f"float: {value:.2f}"


@describe.register
def _(value: str):
    return f"str of length {len(value)}"


@describe.register
def _(value: list):
    return f"list of {len(value)} items"


@describe.register(dict)           # explicit-type form, works without annotations
def _(value):
    return "dict with keys: " + ", ".join(sorted(value))


# PRO TIP: for methods inside a class, use functools.singledispatchmethod.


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
    print("Day 34 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
