"""
Day 41 - Testing
================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Then run the REAL test suites in this folder from your terminal:
       python -m unittest -v
   They test shopping.py and textutils.py, which sit next to this file.

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

import doctest
import io
import os
import sys
import unittest
from unittest import mock

import shopping
import textutils
from shopping import ShoppingCart, apply_discount


def run_tests(*test_classes, verbosity=2):
    """Helper: run TestCase classes and print the report to the screen.

    (Normally you'd type "python -m unittest" in a terminal instead. This
    helper lets the lesson show test runs as it goes.)
    """
    suite = unittest.TestSuite()
    for test_class in test_classes:
        suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(test_class))
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=verbosity)
    return runner.run(suite)


# =============================================================================
# 1. WHY WRITE TESTS?
# =============================================================================
print("=" * 60)
print("1. Why write tests?")
print("=" * 60)

# A test is code that checks other code. Instead of running your program and
# eyeballing the output every time you change something, you write the checks
# ONCE and re-run them in a second, forever.
print("Tests let you:")
print("  - change code without fear (they shout if you break something)")
print("  - find bugs minutes after writing them, not weeks later")
print("  - document how your code is supposed to behave")


# =============================================================================
# 2. THE SIMPLEST TEST: assert
# =============================================================================
print()
print("=" * 60)
print("2. The simplest test: assert")
print("=" * 60)

# "assert condition, message" does nothing if the condition is True,
# and raises AssertionError(message) if it's False.
assert apply_discount(100, 25) == 75.0, "25% off 100 should be 75"
print("assert apply_discount(100, 25) == 75.0  -> passed silently")

try:
    assert apply_discount(100, 10) == 85.0, "10% off 100 should be 90, not 85"
except AssertionError as error:
    print("A failing assert raises AssertionError:", error)

# GOTCHA: "python -O" (optimise) REMOVES assert statements. Use assert for
#         tests and sanity checks - never to validate user input in real code.


# =============================================================================
# 3. unittest: TEST CASES AND TEST METHODS
# =============================================================================
print()
print("=" * 60)
print("3. unittest basics")
print("=" * 60)


# A test case is a class that inherits from unittest.TestCase.
# Every method whose name starts with "test" is ONE test.
class TestDiscount(unittest.TestCase):
    def test_quarter_off(self):
        self.assertEqual(apply_discount(100, 25), 75.0)   # "these two must be equal"

    def test_full_discount_is_free(self):
        self.assertEqual(apply_discount(80, 100), 0.0)

    def test_negative_percent_is_rejected(self):
        with self.assertRaises(ValueError):                # "this block must raise"
            apply_discount(100, -5)


run_tests(TestDiscount)
# NOTE: each "... ok" line is one passing test. "OK" at the end = all passed.


# =============================================================================
# 4. THE MOST USEFUL ASSERTIONS
# =============================================================================
print()
print("=" * 60)
print("4. Assertion methods")
print("=" * 60)

assertions = [
    ("assertEqual(a, b)", "a == b"),
    ("assertNotEqual(a, b)", "a != b"),
    ("assertTrue(x) / assertFalse(x)", "bool(x) is True / False"),
    ("assertIs(a, b) / assertIsNone(x)", "a is b / x is None"),
    ("assertIn(a, b)", "a in b"),
    ("assertAlmostEqual(a, b)", "equal to 7 decimal places (for floats!)"),
    ("assertRaises(Error)", "the code raises Error"),
    ("assertCountEqual(a, b)", "same elements, any order"),
]
for method, meaning in assertions:
    print(f"  self.{method:<34} checks {meaning}")
# PRO TIP: specific assertions give better failure messages than assertTrue.
#          assertEqual(x, 5) says "4 != 5"; assertTrue(x == 5) just says "False is not true".


# =============================================================================
# 5. FIXTURES: setUp AND tearDown
# =============================================================================
print()
print("=" * 60)
print("5. setUp and tearDown")
print("=" * 60)


class TestCart(unittest.TestCase):
    def setUp(self):
        # Runs BEFORE each test -> every test gets its own fresh cart.
        self.cart = ShoppingCart()
        self.cart.add("apple", 0.50, quantity=4)

    def tearDown(self):
        # Runs AFTER each test, even if it failed. Clean up files, connections...
        del self.cart

    def test_total(self):
        self.assertEqual(self.cart.total(), 2.0)

    def test_add_more_apples(self):
        self.cart.add("apple", 0.50)          # changes only THIS test's cart
        self.assertEqual(len(self.cart), 5)

    def test_still_four_apples(self):
        self.assertEqual(len(self.cart), 4)   # unaffected by the test above


run_tests(TestCart)
# PRO TIP: setUpClass / tearDownClass (classmethods) run ONCE per class - use
#          them for expensive shared setup, like starting a test database.


# =============================================================================
# 6. TABLE-DRIVEN TESTS WITH subTest
# =============================================================================
print()
print("=" * 60)
print("6. subTest")
print("=" * 60)


class TestDiscountTable(unittest.TestCase):
    def test_many_prices(self):
        cases = [(100, 10, 90.0), (50, 50, 25.0), (10, 33.3, 6.67)]
        for price, percent, expected in cases:
            # Each subTest is reported separately, and a failure doesn't stop
            # the remaining cases from running.
            with self.subTest(price=price, percent=percent):
                self.assertEqual(apply_discount(price, percent), expected)


run_tests(TestDiscountTable)


# =============================================================================
# 7. WHAT A FAILING TEST LOOKS LIKE
# =============================================================================
print()
print("=" * 60)
print("7. A failing test (on purpose!)")
print("=" * 60)


class TestWithABug(unittest.TestCase):
    def test_wrong_expectation(self):
        # The CODE is right but this expectation is wrong - so the test fails.
        self.assertEqual(apply_discount(100, 10), 85.0)


# We capture the report in a string so we can show a short version of it.
report = io.StringIO()
unittest.TextTestRunner(stream=report, verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestWithABug)
)
for line in report.getvalue().splitlines():
    if line.startswith(("FAIL", "AssertionError", "Ran", "FAILED")):
        print("   ", line)
# NOTE: read failures like errors: the AssertionError line tells you what the
#       code returned (90.0) versus what the test expected (85.0).


# =============================================================================
# 8. MOCKING: FAKING THE SLOW, UNRELIABLE PARTS
# =============================================================================
print()
print("=" * 60)
print("8. Mocking")
print("=" * 60)

# A MagicMock is a fake object that accepts any call and records it.
fake_api = mock.MagicMock(return_value=1.25)   # calling it returns 1.25
print("fake_api('EUR') ->", fake_api("EUR"))
print("was it called?  ->", fake_api.called, "| with:", fake_api.call_args)
fake_api.assert_called_once_with("EUR")         # raises AssertionError if not true

# side_effect makes a mock raise an exception (or return values in turn).
flaky = mock.MagicMock(side_effect=[TimeoutError("slow"), 0.9])
try:
    flaky()
except TimeoutError as error:
    print("1st call raised:", error, "| 2nd call returned:", flaky())

# patch() TEMPORARILY replaces a real name with a mock, then restores it.
# shopping.total_in_currency() calls fetch_exchange_rate(), which would need
# the internet. In tests we swap it out:
cart = ShoppingCart()
cart.add("book", 20.0)
with mock.patch("shopping.fetch_exchange_rate", return_value=0.5) as fake_fetch:
    print("total in GBP with a mocked rate:", shopping.total_in_currency(cart, "GBP"))
    fake_fetch.assert_called_once_with("GBP")
print("after the with-block the real function is back:", shopping.fetch_exchange_rate.__name__)

# GOTCHA: patch where the name is LOOKED UP, not where it's defined. If a module
#         did "from shopping import fetch_exchange_rate", you'd have to patch
#         "that_module.fetch_exchange_rate" - patching "shopping...." would miss it.


# =============================================================================
# 9. DOCTEST: EXAMPLES IN DOCSTRINGS THAT ARE ALSO TESTS
# =============================================================================
print()
print("=" * 60)
print("9. doctest")
print("=" * 60)

# textutils.py has examples like:   >>> slugify("Hello, World!")
#                                    'hello-world'
# doctest runs every ">>>" line and compares the output.
results = doctest.testmod(textutils, verbose=False)
print(f"textutils doctests: {results.attempted} examples, {results.failed} failures")
# NOTE: doctests are great for keeping DOCUMENTATION correct. For thorough
#       testing (edge cases, setup, mocks) use unittest or pytest.


# =============================================================================
# 10. RUNNING TESTS FROM THE TERMINAL
# =============================================================================
print()
print("=" * 60)
print("10. Running tests from the terminal")
print("=" * 60)
print("  python -m unittest                   # find and run all test*.py files")
print("  python -m unittest -v                # verbose: one line per test")
print("  python -m unittest test_shopping     # one file")
print("  python -m unittest test_shopping.TestShoppingCart.test_total   # one test")
print("  python -m doctest textutils.py -v    # doctests")
print("  pytest                               # if installed: runs all of the above styles")

# Run this folder's real suites quietly and summarise:
here = os.path.dirname(os.path.abspath(__file__))   # this lesson's folder, wherever you run from
suite = unittest.defaultTestLoader.discover(start_dir=here, pattern="test*.py", top_level_dir=here)
result = unittest.TextTestRunner(stream=io.StringIO(), verbosity=0).run(suite)
print(f"\nThis folder's test suites: {result.testsRun} tests run, "
      f"{len(result.failures)} failures, {len(result.errors)} errors")


# =============================================================================
# 11. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("11. Pro corner")
print("=" * 60)


# PRO TIP: skip and expectedFailure document known gaps instead of deleting tests.
class TestMarkers(unittest.TestCase):
    @unittest.skipIf(sys.platform.startswith("win"), "POSIX-only behaviour")
    def test_posix_paths(self):
        self.assertTrue("/".join(["a", "b"]) == "a/b")

    @unittest.expectedFailure
    def test_known_bug(self):
        self.assertEqual(round(2.675, 2), 2.68)   # binary floats round this to 2.67!


run_tests(TestMarkers, verbosity=1)

# PRO TIP: autospec=True makes a mock enforce the real signature, catching tests
#          that call a function wrongly (a classic way mocks hide real bugs).
with mock.patch("shopping.fetch_exchange_rate", autospec=True) as strict_fake:
    try:
        strict_fake("EUR", "oops")
    except TypeError as error:
        print("autospec caught a wrong call:", error)

# PRO TIP: the TEST PYRAMID - many fast unit tests, fewer integration tests,
#          very few slow end-to-end tests. Measure coverage with:
#              python -m pip install coverage
#              coverage run -m unittest && coverage report -m
#          Coverage shows which lines NEVER ran - not whether the tests are good.
print("Test pyramid: lots of unit tests > some integration tests > few end-to-end tests")


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- unittest.TestCase classes; test_* methods; assertEqual/assertRaises/...")
print("- setUp/tearDown give every test a fresh starting point")
print("- subTest for table-driven tests; doctest for examples in docstrings")
print("- mock.MagicMock and mock.patch replace slow or unreliable dependencies")
print("- Patch where a name is looked up; use autospec=True")
print("\nNext up: Day 42 - Debugging & Logging!")
