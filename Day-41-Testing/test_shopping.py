"""
test_shopping.py - a real test suite for shopping.py.

Run it (from this folder) any of these ways:
    python -m unittest                    # discover and run every test_*.py file
    python -m unittest -v test_shopping   # just this file, one line per test
    python test_shopping.py               # works too, thanks to unittest.main() at the bottom
    pytest                                # if you've installed pytest - it runs TestCase classes too

Every test follows the same three steps, often called "Arrange, Act, Assert":
    1. ARRANGE - set up the objects and data you need
    2. ACT     - call the code you're testing
    3. ASSERT  - check the result is what you expected
"""

import unittest
from unittest import mock

import shopping
from shopping import ShoppingCart, apply_discount, total_in_currency


class TestApplyDiscount(unittest.TestCase):
    """Tests for a PURE function: no setup needed, just inputs and outputs."""

    def test_quarter_off(self):
        self.assertEqual(apply_discount(100, 25), 75.0)

    def test_zero_percent_changes_nothing(self):
        self.assertEqual(apply_discount(19.99, 0), 19.99)

    def test_result_is_rounded_to_cents(self):
        # 10 * (1 - 0.333) = 6.67 after rounding
        self.assertEqual(apply_discount(10, 33.3), 6.67)

    def test_many_cases_with_subtest(self):
        # subTest runs every case and reports EACH failure separately,
        # instead of stopping at the first one like a plain loop would.
        cases = [(100, 10, 90.0), (50, 50, 25.0), (80, 100, 0.0), (0, 30, 0.0)]
        for price, percent, expected in cases:
            with self.subTest(price=price, percent=percent):
                self.assertEqual(apply_discount(price, percent), expected)

    def test_invalid_percent_raises(self):
        # assertRaises as a context manager: the block MUST raise ValueError.
        for bad_percent in (-1, 101, 250):
            with self.subTest(percent=bad_percent):
                with self.assertRaises(ValueError):
                    apply_discount(100, bad_percent)

    def test_error_message_mentions_the_rule(self):
        # assertRaisesRegex also checks the message (a regular expression).
        with self.assertRaisesRegex(ValueError, "between 0 and 100"):
            apply_discount(100, 120)


class TestShoppingCart(unittest.TestCase):
    """Tests for a class with STATE."""

    def setUp(self):
        # setUp runs before EVERY test method, so each test gets a brand-new
        # cart. Tests must never depend on each other or on running order.
        self.cart = ShoppingCart()
        self.cart.add("apple", 0.50, quantity=4)
        self.cart.add("bread", 2.25)

    def tearDown(self):
        # tearDown runs after every test (even failing ones). Use it to close
        # files, delete temp folders, etc. Nothing to clean up here.
        pass

    def test_total(self):
        self.assertEqual(self.cart.total(), 4.25)

    def test_len_counts_units(self):
        self.assertEqual(len(self.cart), 5)

    def test_adding_same_item_increases_quantity(self):
        self.cart.add("apple", 0.50, quantity=2)
        self.assertEqual(self.cart.quantity_of("apple"), 6)

    def test_remove(self):
        self.cart.remove("bread")
        self.assertEqual(self.cart.quantity_of("bread"), 0)
        self.assertAlmostEqual(self.cart.total(), 2.0)   # floats: compare "almost"

    def test_remove_missing_item_raises_key_error(self):
        with self.assertRaises(KeyError):
            self.cart.remove("caviar")

    def test_rejects_bad_quantity(self):
        with self.assertRaises(ValueError):
            self.cart.add("pear", 1.00, quantity=0)

    def test_new_cart_is_empty(self):
        empty = ShoppingCart()
        self.assertEqual(len(empty), 0)
        self.assertEqual(empty.total(), 0)


class TestTotalInCurrency(unittest.TestCase):
    """Tests for code with an external dependency, using mocks."""

    def setUp(self):
        self.cart = ShoppingCart()
        self.cart.add("book", 20.00)

    def test_usd_needs_no_api_call(self):
        # patch.object swaps shopping.fetch_exchange_rate for a mock during the
        # "with" block, then restores the real function automatically.
        with mock.patch.object(shopping, "fetch_exchange_rate") as fake_fetch:
            self.assertEqual(total_in_currency(self.cart, "USD"), 20.00)
        fake_fetch.assert_not_called()

    # @mock.patch("module.name") does the same as a decorator. The mock is
    # passed in as an extra argument. IMPORTANT: patch the name WHERE IT IS
    # LOOKED UP - total_in_currency looks up fetch_exchange_rate in shopping.
    @mock.patch("shopping.fetch_exchange_rate", return_value=0.5)
    def test_converts_with_rate(self, fake_fetch):
        self.assertEqual(total_in_currency(self.cart, "GBP"), 10.00)
        fake_fetch.assert_called_once_with("GBP")      # called exactly once, with "GBP"

    @mock.patch("shopping.fetch_exchange_rate", side_effect=ConnectionError("API down"))
    def test_api_failure_propagates(self, fake_fetch):
        # side_effect=an exception makes the mock RAISE it when called.
        with self.assertRaises(ConnectionError):
            total_in_currency(self.cart, "EUR")

    @mock.patch("shopping.fetch_exchange_rate", return_value=0)
    def test_rejects_nonsense_rate(self, fake_fetch):
        with self.assertRaises(ValueError):
            total_in_currency(self.cart, "JPY")

    def test_autospec_catches_wrong_calls(self):
        # autospec=True makes the mock copy the real function's SIGNATURE,
        # so calling it with the wrong arguments fails - just like the real thing.
        with mock.patch("shopping.fetch_exchange_rate", autospec=True) as fake_fetch:
            fake_fetch.return_value = 2.0
            with self.assertRaises(TypeError):
                fake_fetch("EUR", "extra argument")


if __name__ == "__main__":
    unittest.main()
