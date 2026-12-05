# Day 41 - Testing

> **Phase 5 - Professional Python** · ⏱️ ~75 min · Level: 🟡 Intermediate

[⬅️ Day 40 - Virtual Environments & Packaging](../Day-40-Virtual-Environments-and-Packaging/README.md) · [🏠 Course Home](../README.md) · [Day 42 - Debugging & Logging ➡️](../Day-42-Debugging-and-Logging/README.md)

---

## 🎯 What you'll learn today

- Why automated tests matter, and the **Arrange, Act, Assert** pattern
- Writing tests with **`unittest`**: `TestCase`, `test_` methods and assertions
- Fixtures with `setUp` / `tearDown`, and table-driven tests with `subTest`
- Testing that errors are raised (`assertRaises`)
- **Mocking** slow or unreliable dependencies with `unittest.mock`
- **doctest**, an intro to **pytest**, and **test-driven development** (TDD)

### 📁 Files in this folder

| File | What it is |
|------|-----------|
| [`lesson.py`](lesson.py) | The walkthrough. It runs small test suites as it goes. |
| [`shopping.py`](shopping.py) | Ordinary code to test: a pure function, a class and an external API call |
| [`textutils.py`](textutils.py) | Helpers whose docstrings contain doctests |
| [`test_shopping.py`](test_shopping.py) | A realistic test suite: fixtures, `subTest`, `assertRaises`, `patch`, `autospec` |
| [`test_textutils.py`](test_textutils.py) | More tests, plus doctests added through `load_tests` |
| [`exercises.py`](exercises.py) / [`solutions.py`](solutions.py) | Today *you* write the tests |

Run the real suites from this folder:

```bash
python -m unittest -v
```

---

## 📖 Lesson

### 1. Why test?

A **test** is code that checks other code. You write the checks once and rerun
them in a second, every time you change something. Tests let you change code
without fear, catch bugs minutes after writing them, and document how the code should behave.

Most tests follow three steps:

```python
cart = ShoppingCart()             # 1. ARRANGE - set things up
cart.add("apple", 0.50, 4)        # 2. ACT     - do the thing
assert cart.total() == 2.0        # 3. ASSERT  - check the result
```

### 2. Your first `unittest` test

```python
import unittest
from shopping import apply_discount

class TestDiscount(unittest.TestCase):          # inherit from TestCase
    def test_quarter_off(self):                 # every test_* method is one test
        self.assertEqual(apply_discount(100, 25), 75.0)

    def test_negative_percent_is_rejected(self):
        with self.assertRaises(ValueError):     # this block MUST raise ValueError
            apply_discount(100, -5)

if __name__ == "__main__":
    unittest.main()
```

```
$ python -m unittest -v test_discount
test_negative_percent_is_rejected ... ok
test_quarter_off ... ok
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
```

### 3. The most useful assertions

| Method | Checks |
|--------|--------|
| `assertEqual(a, b)` / `assertNotEqual` | `a == b` / `a != b` |
| `assertTrue(x)` / `assertFalse(x)` | truthiness |
| `assertIs(a, b)` / `assertIsNone(x)` | identity / `is None` |
| `assertIn(a, b)` | `a in b` |
| `assertAlmostEqual(a, b)` | floats equal to 7 decimal places |
| `assertRaises(E)` / `assertRaisesRegex(E, "msg")` | an exception (and its message) |
| `assertCountEqual(a, b)` | same elements, in any order |

### 4. Fixtures: `setUp` and `tearDown`

```python
class TestCart(unittest.TestCase):
    def setUp(self):                  # runs before EACH test
        self.cart = ShoppingCart()
        self.cart.add("apple", 0.50, quantity=4)

    def tearDown(self):               # runs after EACH test, even failing ones
        pass                          # close files, delete temp folders...
```

Every test gets a **fresh** cart. Tests must never depend on each other or on their order.

### 5. Table-driven tests with `subTest`

```python
def test_many_prices(self):
    cases = [(100, 10, 90.0), (50, 50, 25.0), (10, 33.3, 6.67)]
    for price, percent, expected in cases:
        with self.subTest(price=price, percent=percent):
            self.assertEqual(apply_discount(price, percent), expected)
```

Each case is reported on its own, and one failure doesn't hide the rest.

### 6. Mocking

Real code talks to the network, databases, clocks and email servers. Those are slow,
unreliable, or have side effects you don't want in tests. A **mock** stands in for them:

```python
from unittest import mock

fake_api = mock.MagicMock(return_value=1.25)
fake_api("EUR")                          # -> 1.25
fake_api.assert_called_once_with("EUR")  # verify HOW it was used

# Temporarily replace a real function:
with mock.patch("shopping.fetch_exchange_rate", return_value=0.5) as fake_fetch:
    assert total_in_currency(cart, "GBP") == 10.0
    fake_fetch.assert_called_once_with("GBP")
```

- `return_value=` sets what the mock returns
- `side_effect=SomeError(...)` makes it raise (or give a list of values to return in turn)
- ⚠️ **Patch where the name is looked up**, not where it's defined

### 7. doctest

Examples in docstrings can be tests:

```python
def slugify(text):
    """
    >>> slugify("Hello, World!")
    'hello-world'
    """
```

```bash
python -m doctest textutils.py -v
```

### 8. pytest (the popular alternative)

pytest isn't in the standard library (`python -m pip install pytest`), but many
projects use it. It runs your `unittest` tests too:

| unittest | pytest |
|----------|--------|
| `class TestX(unittest.TestCase):` | plain `def test_x():` functions |
| `self.assertEqual(a, b)` | `assert a == b` (pytest shows a detailed diff) |
| `with self.assertRaises(ValueError):` | `with pytest.raises(ValueError):` |
| `setUp()` | `@pytest.fixture` functions, injected by parameter name |
| `subTest` loops | `@pytest.mark.parametrize("n, expected", [...])` |
| `mock.patch(...)` | `monkeypatch.setattr(...)` (or still `mock.patch`) |
| `python -m unittest` | `pytest` / `pytest -k name` / `pytest -x` (stop on first failure) |

```python
import pytest
from shopping import apply_discount

@pytest.mark.parametrize("price, percent, expected", [(100, 10, 90.0), (50, 50, 25.0)])
def test_discount(price, percent, expected):
    assert apply_discount(price, percent) == expected

def test_bad_percent():
    with pytest.raises(ValueError, match="between 0 and 100"):
        apply_discount(100, 120)
```

### 9. Test-driven development (TDD)

1. 🔴 **Red**: write a test for behaviour that doesn't exist yet. Watch it fail.
2. 🟢 **Green**: write the simplest code that makes it pass.
3. 🔵 **Refactor**: clean up, while the tests keep you safe.

Exercise 8 is a TDD exercise: the tests are written, and you make them pass.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Method named `check_total` instead of `test_total` | The test silently never runs | Test methods must start with `test` |
| Test file named `shopping_tests.py` | `python -m unittest` doesn't find it | Name files `test_*.py` |
| Tests that share state or depend on order | Pass alone, fail together (or the reverse) | Build fresh objects in `setUp` |
| `assertEqual(0.1 + 0.2, 0.3)` | Fails because of float rounding | `assertAlmostEqual` |
| Patching `shopping.send` when the code did `from shopping import send` | The real function still runs | Patch where it's looked up: `the_module.send` |
| Only testing the "happy path" | Bugs hide in edge cases | Test empty input, zero, negatives, errors and boundaries |
| A test that can't fail | False confidence | Break the code on purpose and check that the test goes red |

---

## 🧠 Pro Corner

**The test pyramid.** Lots of fast, isolated **unit** tests at the base, fewer
**integration** tests (real database, real filesystem) in the middle, and a handful of
slow **end-to-end** tests at the top. Unit tests should run in milliseconds. If
your suite takes minutes, people stop running it.

**Good tests are F.I.R.S.T.:** Fast, Independent, Repeatable (no network, clock
or randomness without control), Self-validating (pass/fail, no reading output by eye),
and Timely (written with the code).

**Mocking pitfalls:**
- **Over-mocking** tests the *implementation*, not the *behaviour*. Refactors break
  tests even when nothing is wrong. Mock at boundaries (network, time, disk) and
  use real objects inside your own code.
- A bare `MagicMock` accepts *any* attribute and call, so a mock can "pass" when
  the real object would crash. (Typos like `assret_called_once()` raise since
  Python 3.5, and 3.12 catches more misspellings, but `fake.sned()` still succeeds.)
  Use `autospec=True` (or `create_autospec`) so mocks enforce the real API and signatures.
- Prefer **dependency injection** (pass `fetch`, `clock` and `repo` in) over patching. The
  test needs no magic, and the design gets cleaner. Compare Exercises 6 and 7.

**Coverage** shows which lines never ran:

```bash
python -m pip install coverage
coverage run -m unittest
coverage report -m          # or: coverage html
```

100% coverage doesn't mean correct code. It only means every line ran once.
**Mutation testing** (mutmut, cosmic-ray) flips operators in your code and checks
that the tests notice. That's exactly what today's self-check does by hand.

**Beyond examples:** property-based testing with **Hypothesis** generates hundreds
of inputs and shrinks failures to a minimal case. For example: `assert decode(encode(s)) == s` for all strings `s`.

**Useful unittest extras:** `setUpClass` / `setUpModule` for expensive shared setup,
`addCleanup()` (runs even if `setUp` fails half-way), `@unittest.skipIf`,
`@unittest.expectedFailure`, `unittest.IsolatedAsyncioTestCase` for async code
(Day 45), and `python -m unittest -k pattern` to filter tests.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py). Today you write **tests**, and the self-check
grades them by running them against the real code **and** against broken
"mutant" versions. Your tests must pass on the first and fail on the second.

```bash
python exercises.py
```

| # | Exercise | Level |
|---|----------|-------|
| 1 | Test `is_even` | 🟢 |
| 2 | Test `capitalize_words` | 🟢 |
| 3 | Test errors with `assertRaises` | 🟢 |
| 4 | Table-driven tests with `subTest` | 🟡 |
| 5 | `setUp` and a class with state | 🟡 |
| 6 | Mock a dependency you pass in | 🟡 |
| 7 | Patch a function with `mock.patch` | 🔴 |
| 8 | TDD: make the given tests pass | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py). It also shows the pytest version of several tests.

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is the difference between a unit test and an integration test?</b></summary>

A unit test checks one small piece (a function or class) in isolation, with
external dependencies replaced by fakes. It's fast and pinpoints failures. An
integration test checks that several real components work together (code plus a real
database or filesystem). It's slower, and it catches wiring and configuration problems unit tests miss.
</details>

<details>
<summary><b>Q2. What does "patch where it's looked up" mean?</b></summary>

`mock.patch("a.b.name")` replaces the attribute `name` on module `a.b`. If module
`app` did `from services import send`, then `app.send` is a separate reference,
so you must patch `app.send`. Patching `services.send` would leave `app`
calling the original.
</details>

<details>
<summary><b>Q3. Mock vs stub vs fake?</b></summary>

A **stub** returns canned answers. A **mock** also records calls so you can assert
on interactions (`assert_called_once_with`). A **fake** is a working but simplified
implementation, such as an in-memory repository instead of a database. `MagicMock` can act as a stub or a mock.
</details>

<details>
<summary><b>Q4. Is 100% code coverage a good goal?</b></summary>

It's a useful signal, not a goal. Coverage proves lines *ran*, not that their
results were *checked*. A test with no assertions can reach 100%. Focus on
testing behaviour and edge cases. Use coverage to find untested code, and
mutation testing to judge test quality.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and `python -m unittest -v` in this folder
- [ ] I can write a `TestCase` with several `test_` methods
- [ ] I can use `setUp`, `subTest` and `assertRaises`
- [ ] I can replace a dependency with `MagicMock` and `mock.patch`
- [ ] I can explain "patch where it's looked up"
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges and tried pytest and coverage

---

## 📚 Further reading

- [`unittest`: Unit testing framework](https://docs.python.org/3/library/unittest.html)
- [`unittest.mock`: getting started](https://docs.python.org/3/library/unittest.mock-examples.html)
- [`doctest`](https://docs.python.org/3/library/doctest.html)
- [pytest documentation](https://docs.pytest.org/)
- [Coverage.py](https://coverage.readthedocs.io/)
- [Hypothesis (property-based testing)](https://hypothesis.readthedocs.io/)

---

[⬅️ Day 40](../Day-40-Virtual-Environments-and-Packaging/README.md) · [🏠 Course Home](../README.md) · [Day 42 ➡️](../Day-42-Debugging-and-Logging/README.md)
