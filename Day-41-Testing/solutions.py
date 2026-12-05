"""
Day 41 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
the same tests written with pytest, which many teams prefer.

Run this file to confirm every solution passes:   python solutions.py
"""

import io
import re
import unittest
from unittest import mock


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Test is_even
# -----------------------------------------------------------------------------
def is_even(n):
    return n % 2 == 0


class TestIsEven(unittest.TestCase):
    # Test BOTH outcomes. A suite that only checks even numbers can't tell
    # is_even apart from "return True".
    def test_even_numbers(self):
        for n in (0, 2, 10, -4):          # include zero and negatives: edge cases!
            with self.subTest(n=n):
                self.assertTrue(is_even(n))

    def test_odd_numbers(self):
        for n in (1, 7, -3):
            with self.subTest(n=n):
                self.assertFalse(is_even(n))

# PRO VERSION (pytest): plain functions, plain assert, parametrize for tables:
#     @pytest.mark.parametrize("n", [0, 2, 10, -4])
#     def test_even_numbers(n):
#         assert is_even(n)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Test capitalize_words
# -----------------------------------------------------------------------------
def capitalize_words(text):
    return " ".join(word.capitalize() for word in text.split())


class TestCapitalizeWords(unittest.TestCase):
    def test_every_word_is_capitalized(self):
        # Three words -> a mutant that only fixes the FIRST word is caught.
        self.assertEqual(capitalize_words("hello big world"), "Hello Big World")

    def test_mixed_case_input(self):
        # Mixed case catches mutants that return the text unchanged or upper().
        self.assertEqual(capitalize_words("pYTHON is FUN"), "Python Is Fun")


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Test errors with assertRaises
# -----------------------------------------------------------------------------
def safe_divide(a, b):
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


class TestSafeDivide(unittest.TestCase):
    def test_division_keeps_decimals(self):
        # 7 / 2 = 3.5 - a whole-number answer like 6 / 2 would NOT catch "//".
        self.assertEqual(safe_divide(7, 2), 3.5)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            safe_divide(1, 0)

# PRO VERSION (pytest):
#     with pytest.raises(ValueError, match="zero"):
#         safe_divide(1, 0)


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Table-driven tests with subTest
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
    def test_table(self):
        cases = [
            (1, "1"), (2, "2"),                 # neither
            (3, "Fizz"), (9, "Fizz"),           # divisible by 3
            (5, "Buzz"), (10, "Buzz"),          # divisible by 5
            (15, "FizzBuzz"), (30, "FizzBuzz"),  # divisible by both
        ]
        for n, expected in cases:
            with self.subTest(n=n):
                self.assertEqual(fizzbuzz(n), expected)


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - setUp and a class with state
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
    def setUp(self):
        # A fresh account before EVERY test, so tests can't affect each other.
        self.account = BankAccount("Ana", 100)

    def test_deposit_increases_balance(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)   # catches "adds twice" (200)

    def test_withdraw_decreases_balance(self):
        self.account.withdraw(30)
        self.assertEqual(self.account.balance, 70)

    def test_overdraft_raises(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(101)
        self.assertEqual(self.account.balance, 100)   # and nothing changed

    def test_non_positive_deposit_raises(self):
        for amount in (0, -5):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.account.deposit(amount)

# PRO VERSION (pytest): a fixture replaces setUp and is injected by name:
#     @pytest.fixture
#     def account():
#         return BankAccount("Ana", 100)
#
#     def test_deposit_increases_balance(account):
#         account.deposit(50)
#         assert account.balance == 150


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Mock a dependency you pass in
# -----------------------------------------------------------------------------
def weather_report(city, fetch):
    data = fetch(city)
    return f"{city}: {data['temp']}C, {data['sky']}"


class TestWeatherReport(unittest.TestCase):
    def test_report_for_paris(self):
        fake_fetch = mock.MagicMock(return_value={"temp": 21, "sky": "sunny"})
        self.assertEqual(weather_report("Paris", fake_fetch), "Paris: 21C, sunny")
        # Checking HOW the dependency was called catches "always London".
        fake_fetch.assert_called_once_with("Paris")

    def test_report_for_tokyo(self):
        fake_fetch = mock.MagicMock(return_value={"temp": 8, "sky": "rain"})
        self.assertEqual(weather_report("Tokyo", fake_fetch), "Tokyo: 8C, rain")
        fake_fetch.assert_called_once_with("Tokyo")

# NOTE: because weather_report takes `fetch` as a PARAMETER (dependency
# injection), testing it needs no patching at all - just pass a fake.
# Designing code this way makes it much easier to test.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Patch a function the code looks up by name
# -----------------------------------------------------------------------------
USERS = {1: "ana@example.com", 2: "ben@example.com"}


def send_email(address, message):
    raise RuntimeError("tests must not send real emails - patch send_email!")


def notify_user(user_id):
    send_email(USERS[user_id], "Your order has shipped!")
    return True


class TestNotifyUser(unittest.TestCase):
    def test_emails_the_right_user(self):
        # Patch the name in THIS module, because that's where notify_user looks
        # it up. The real send_email is restored when the with-block ends.
        with mock.patch(f"{__name__}.send_email") as fake_send:
            self.assertTrue(notify_user(2))
        fake_send.assert_called_once_with("ben@example.com", "Your order has shipped!")

    # The decorator form passes the mock in as an extra argument.
    @mock.patch(f"{__name__}.send_email")
    def test_emails_user_one(self, fake_send):
        notify_user(1)
        fake_send.assert_called_once_with("ana@example.com", "Your order has shipped!")

# GOTCHA: if another module did "from solutions import send_email", it holds
# its OWN reference. Patching solutions.send_email wouldn't affect it - you'd
# patch "other_module.send_email". Patch where the name is LOOKED UP.
# PRO VERSION: mock.patch.object(module, "send_email", autospec=True) also
# fails the test if notify_user calls send_email with the wrong signature.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Test-Driven Development: make these tests pass
# -----------------------------------------------------------------------------
# One regular expression describes the whole format: optional hours, then
# optional minutes, then optional seconds, in that order. fullmatch() makes
# sure there's nothing else in the string ("5x", "90" and "1m1h" don't match).
_DURATION = re.compile(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?")


def parse_duration(text):
    cleaned = text.replace(" ", "").lower()
    match = _DURATION.fullmatch(cleaned)
    if not cleaned or match is None:      # "" matches the pattern, so check it too
        raise ValueError(f"invalid duration: {text!r}")
    hours, minutes, seconds = (int(group) if group else 0 for group in match.groups())
    return hours * 3600 + minutes * 60 + seconds

# NOTE: the TDD rhythm is RED (write a failing test) -> GREEN (simplest code
# that passes) -> REFACTOR (clean up while the tests keep you safe).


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
# SELF-CHECK - proves every solution above passes (same checks as exercises.py).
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
    print("Day 41 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
