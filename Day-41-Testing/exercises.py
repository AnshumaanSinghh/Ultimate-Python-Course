"""
Day 41 - Exercises
==================

Today YOU write the tests!

How to work through this file
-----------------------------
1. Each exercise gives you some finished code (the "code under test") and an
   empty TestCase class. Add test methods (names must start with test_).
2. Run the file:   python exercises.py
3. The self-check grades your tests in two ways:
     - they must PASS when run against the correct code, and
     - they must FAIL when run against deliberately broken versions ("mutants").
   A test suite that can't catch bugs isn't doing its job!
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again.

Exercise 8 is the other way round: the tests are written, you write the code
(that's Test-Driven Development).

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import io
import unittest
from unittest import mock


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Test is_even
# Write at least 2 tests for is_even(). Test even AND odd numbers.
# -----------------------------------------------------------------------------
def is_even(n):
    return n % 2 == 0


class TestIsEven(unittest.TestCase):
    pass  # TODO: add methods like  def test_four_is_even(self): ...


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Test capitalize_words
# capitalize_words("hello big world") -> "Hello Big World"
# Write at least 2 tests. Make sure EVERY word is checked, not just the first.
# -----------------------------------------------------------------------------
def capitalize_words(text):
    return " ".join(word.capitalize() for word in text.split())


class TestCapitalizeWords(unittest.TestCase):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Test errors with assertRaises
# Write at least 2 tests for safe_divide():
#   - a normal division (pick numbers whose answer isn't a whole number!)
#   - dividing by zero raises ValueError (use: with self.assertRaises(ValueError):)
# -----------------------------------------------------------------------------
def safe_divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


class TestSafeDivide(unittest.TestCase):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Table-driven tests with subTest
# Write a test that checks fizzbuzz() against a table of cases using
#     for n, expected in cases:
#         with self.subTest(n=n):
#             ...
# Include numbers divisible by 3, by 5, by both, and by neither.
# (At least 1 test method is required here.)
# -----------------------------------------------------------------------------
def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


class TestFizzBuzz(unittest.TestCase):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - setUp and a class with state
# Use setUp() to create a fresh BankAccount("Ana", 100) as self.account.
# Write at least 3 tests covering:
#   - deposit increases the balance
#   - withdrawing more than the balance raises ValueError
#   - depositing zero or a negative amount raises ValueError
# -----------------------------------------------------------------------------
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


class TestBankAccount(unittest.TestCase):
    pass  # TODO: start with  def setUp(self): ...


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Mock a dependency you pass in
# weather_report() calls fetch(city), which in real life would call a web API.
# Write at least 2 tests that pass in a mock.MagicMock instead, e.g.
#     fake_fetch = mock.MagicMock(return_value={"temp": 21, "sky": "sunny"})
# Check the returned text AND that fake_fetch was called once with the city
# (fake_fetch.assert_called_once_with(...)). Use two different cities.
# -----------------------------------------------------------------------------
def weather_report(city, fetch):
    data = fetch(city)
    return f"{city}: {data['temp']}C, {data['sky']}"


class TestWeatherReport(unittest.TestCase):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Patch a function the code looks up by name
# notify_user() calls send_email(), which must NEVER run in tests (here it
# raises an error to prove the point). Write at least 2 tests that replace it
# with mock.patch for the duration of the test:
#     with mock.patch(f"{__name__}.send_email") as fake_send:
#         ...
# Check that the RIGHT address and message were sent, for two different users.
# (__name__ is this module's name, so the patch targets the send_email that
#  notify_user actually looks up.)
# -----------------------------------------------------------------------------
USERS = {1: "ana@example.com", 2: "ben@example.com"}


def send_email(address, message):
    raise RuntimeError("tests must not send real emails - patch send_email!")


def notify_user(user_id):
    send_email(USERS[user_id], "Your order has shipped!")
    return True


class TestNotifyUser(unittest.TestCase):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Test-Driven Development: make these tests pass
# The tests below are already written. Write parse_duration(text) so they
# all pass. It turns strings like "1h30m" into a number of SECONDS.
# Read the tests carefully - they ARE the specification.
# -----------------------------------------------------------------------------
def parse_duration(text):
    pass  # TODO: write your code here


class TestParseDuration(unittest.TestCase):
    def test_seconds(self):
        self.assertEqual(parse_duration("45s"), 45)

    def test_minutes(self):
        self.assertEqual(parse_duration("2m"), 120)

    def test_hours_and_minutes(self):
        self.assertEqual(parse_duration("1h30m"), 5400)

    def test_all_units(self):
        self.assertEqual(parse_duration("1h2m3s"), 3723)

    def test_spaces_and_case_are_ignored(self):
        self.assertEqual(parse_duration(" 2H 5S "), 7205)

    def test_invalid_input_raises(self):
        for bad in ("", "90", "5x", "h", "1m1h"):
            with self.subTest(text=bad):
                with self.assertRaises(ValueError):
                    parse_duration(bad)


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner that
# runs YOUR tests against the real code and against broken "mutants".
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


def _run(test_class):
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(test_class)
    result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
    return suite.countTestCases(), result


def _first_problem(result):
    problems = result.failures + result.errors
    return problems[0][1].strip().splitlines()[-1] if problems else ""


def _mutation_check(test_class, name, mutants, min_tests=2):
    count, result = _run(test_class)
    assert count >= min_tests, f"write at least {min_tests} test method(s) in {test_class.__name__} (names start with test_)"
    assert result.wasSuccessful(), f"your tests should PASS on the real {name}, but: {_first_problem(result)}"
    original = globals()[name]
    try:
        for description, mutant in mutants:
            globals()[name] = mutant
            _, result = _run(test_class)
            assert not result.wasSuccessful(), f"your tests didn't catch this bug in {name}: {description}"
    finally:
        globals()[name] = original


def _fizz_wrong_order(n):
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    if n % 15 == 0:
        return "FizzBuzz"
    return str(n)


def _fizz_no_buzz(n):
    return "FizzBuzz" if n % 15 == 0 else "Fizz" if n % 3 == 0 else str(n)


class _OverdraftAccount(BankAccount):
    def withdraw(self, amount):
        self.balance -= amount


class _NegativeDepositAccount(BankAccount):
    def deposit(self, amount):
        self.balance += amount


class _DoubleDepositAccount(BankAccount):
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += 2 * amount


def _test_ex1():
    _mutation_check(TestIsEven, "is_even", [
        ("always returns True", lambda n: True),
        ("checks for ODD numbers", lambda n: n % 2 == 1),
    ])


def _test_ex2():
    _mutation_check(TestCapitalizeWords, "capitalize_words", [
        ("returns the text unchanged", lambda text: text),
        ("returns UPPERCASE", lambda text: text.upper()),
        ("only capitalises the first word", lambda text: text.capitalize()),
    ])


def _test_ex3():
    def no_error(a, b):
        return 0 if b == 0 else a / b

    _mutation_check(TestSafeDivide, "safe_divide", [
        ("returns 0 instead of raising ValueError", no_error),
        ("uses whole-number division //", lambda a, b: a // b),
    ])


def _test_ex4():
    _mutation_check(TestFizzBuzz, "fizzbuzz", [
        ("checks 3 before 15, so 15 gives 'Fizz'", _fizz_wrong_order),
        ("forgets 'Buzz' for multiples of 5", _fizz_no_buzz),
    ], min_tests=1)


def _test_ex5():
    assert "setUp" in TestBankAccount.__dict__, "create the account in a setUp(self) method"
    _mutation_check(TestBankAccount, "BankAccount", [
        ("withdraw allows going below zero", _OverdraftAccount),
        ("deposit accepts negative amounts", _NegativeDepositAccount),
        ("deposit adds the amount twice", _DoubleDepositAccount),
    ], min_tests=3)


def _test_ex6():
    def always_london(city, fetch):
        data = fetch("London")
        return f"{city}: {data['temp']}C, {data['sky']}"

    def wrong_format(city, fetch):
        data = fetch(city)
        return f"{city}: {data['sky']}, {data['temp']}C"

    _mutation_check(TestWeatherReport, "weather_report", [
        ("always fetches London's weather", always_london),
        ("puts sky before temperature", wrong_format),
    ])


def _test_ex7():
    def wrong_user(user_id):
        send_email(USERS[1], "Your order has shipped!")
        return True

    def never_sends(user_id):
        return True

    def wrong_message(user_id):
        send_email(USERS[user_id], "Hello!")
        return True

    _mutation_check(TestNotifyUser, "notify_user", [
        ("always emails user 1", wrong_user),
        ("never sends an email", never_sends),
        ("sends the wrong message", wrong_message),
    ])


def _test_ex8():
    count, result = _run(TestParseDuration)
    assert result.wasSuccessful(), f"make every TestParseDuration test pass - first problem: {_first_problem(result)}"


if __name__ == "__main__":
    print("Day 41 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Test is_even", _test_ex1),
        _check("Exercise 2 - Test capitalize_words", _test_ex2),
        _check("Exercise 3 - Test errors with assertRaises", _test_ex3),
        _check("Exercise 4 - Table-driven tests with subTest", _test_ex4),
        _check("Exercise 5 - setUp and a class with state", _test_ex5),
        _check("Exercise 6 - Mock a dependency you pass in", _test_ex6),
        _check("Exercise 7 - Patch a function", _test_ex7),
        _check("Exercise 8 - TDD: parse_duration", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
