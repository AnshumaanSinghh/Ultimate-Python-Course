"""
shopping.py - a small module that Day 41's tests check.

It is deliberately ordinary code - the kind you'd write in a real project -
so the tests in test_shopping.py show realistic testing techniques:

- apply_discount()       pure function: same input -> same output (easiest to test)
- ShoppingCart           a class with state (use setUp to build a fresh one per test)
- total_in_currency()    depends on a slow, unreliable "web API" (we MOCK it)
"""

from dataclasses import dataclass


def apply_discount(price: float, percent: float) -> float:
    """Return the price after taking off `percent` percent, rounded to cents.

    >>> apply_discount(100, 25)
    75.0
    """
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    if price < 0:
        raise ValueError("price can't be negative")
    return round(price * (1 - percent / 100), 2)


@dataclass
class Item:
    name: str
    unit_price: float
    quantity: int = 1

    @property
    def subtotal(self) -> float:
        return self.unit_price * self.quantity


class ShoppingCart:
    """A cart that holds items by name. Adding the same name again adds quantity."""

    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add(self, name: str, unit_price: float, quantity: int = 1) -> None:
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        if unit_price < 0:
            raise ValueError("unit_price can't be negative")
        if name in self._items:
            self._items[name].quantity += quantity
        else:
            self._items[name] = Item(name, unit_price, quantity)

    def remove(self, name: str) -> None:
        if name not in self._items:
            raise KeyError(f"{name!r} is not in the cart")
        del self._items[name]

    def quantity_of(self, name: str) -> int:
        item = self._items.get(name)
        return item.quantity if item else 0

    def total(self) -> float:
        return round(sum(item.subtotal for item in self._items.values()), 2)

    def __len__(self) -> int:
        """The number of UNITS in the cart (2 apples + 1 pear = 3)."""
        return sum(item.quantity for item in self._items.values())


def fetch_exchange_rate(currency: str) -> float:
    """Pretend to ask a web API for the USD -> `currency` exchange rate.

    In real life this would make a network request: slow, sometimes failing,
    and returning different numbers every day. Tests must NEVER depend on that,
    so they replace ("mock") this function. Calling it for real fails on purpose.
    """
    raise ConnectionError("no network in this example - tests should mock fetch_exchange_rate()")


def total_in_currency(cart: ShoppingCart, currency: str) -> float:
    """Return the cart total converted from USD into `currency`."""
    if currency == "USD":
        return cart.total()             # no conversion needed - no API call
    rate = fetch_exchange_rate(currency)
    if rate <= 0:
        raise ValueError(f"bad exchange rate for {currency}: {rate}")
    return round(cart.total() * rate, 2)
