"""
Day 39 - Type Hints
===================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Optional but recommended: install mypy (pip install mypy) and run
       mypy lesson.py
   to see a type checker in action. This file runs fine without it.

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid
"""

from __future__ import annotations  # PRO TIP: see section 12 - makes all hints lazy strings

import functools
import inspect
from collections.abc import Callable, Iterable, Iterator, Sequence
from typing import (
    TYPE_CHECKING,
    Any,
    Final,
    Generic,
    Literal,
    NewType,
    Optional,
    ParamSpec,
    Protocol,
    TypeAlias,
    TypedDict,
    TypeVar,
    get_type_hints,
    runtime_checkable,
)

# =============================================================================
# 1. WHAT TYPE HINTS ARE (AND AREN'T)
# =============================================================================
print("=" * 60)
print("1. What type hints are")
print("=" * 60)


# A type hint says what TYPE a value is expected to have.
#   name: type          for parameters and variables
#   -> type             for what a function returns
def greet(name: str, excited: bool = False) -> str:
    ending = "!" if excited else "."
    return f"Hello, {name}{ending}"


print(greet("Ana", excited=True))

# GOTCHA: Python does NOT check hints when your code runs. This "works":
print(greet(42))          # Hello, 42.  - no error at runtime!

# So why bother? Hints are read by TOOLS, not by Python itself:
#   - your editor uses them for autocompletion and red squiggly underlines
#   - type checkers (mypy, pyright) find bugs WITHOUT running the code
#   - humans read them as always-up-to-date documentation
# Running "mypy lesson.py" would report the line above:
#   error: Argument 1 to "greet" has incompatible type "int"; expected "str"

# Hints are stored on the function, so tools (and you) can inspect them:
print(get_type_hints(greet))


# =============================================================================
# 2. ANNOTATING VARIABLES
# =============================================================================
print()
print("=" * 60)
print("2. Annotating variables")
print("=" * 60)

age: int = 30                  # usually unnecessary - checkers infer "int"
price: float = 9.99
username: str = "ana"
is_admin: bool = False
# NOTE: annotate a variable when the type isn't obvious, e.g. an empty list:
scores: list[int] = []         # without the hint, a checker can't know what goes in it
print(age, price, username, is_admin, scores)

# PRO TIP: an int is accepted where a float is expected (the "numeric tower"),
#          so `price: float = 10` type-checks.


# =============================================================================
# 3. COLLECTIONS
# =============================================================================
print()
print("=" * 60)
print("3. Collections")
print("=" * 60)

# Since Python 3.9 you can use the built-in types directly with [brackets].
names: list[str] = ["Ana", "Ben"]                  # a list of strings
ages: dict[str, int] = {"Ana": 30, "Ben": 25}      # str keys, int values
point: tuple[float, float] = (1.5, 2.0)            # EXACTLY two floats
row: tuple[int, ...] = (1, 2, 3, 4)                # any number of ints
tags: set[str] = {"python", "typing"}
print(names, ages, point, row, sorted(tags))   # sorted() because set order varies


def total_age(people: dict[str, int]) -> int:
    return sum(people.values())


print("Total age:", total_age(ages))

# PRO TIP: for PARAMETERS, prefer the most general type that works.
#          Sequence[str] accepts lists, tuples and more. Iterable[str] accepts
#          anything you can loop over - even generators.
def shout_all(words: Iterable[str]) -> list[str]:
    return [w.upper() for w in words]


print(shout_all(("a", "b")), shout_all(w for w in ["c"]))


# =============================================================================
# 4. OPTIONAL VALUES AND UNIONS
# =============================================================================
print()
print("=" * 60)
print("4. Optional and unions")
print("=" * 60)


# "X | Y" (Python 3.10+) means "either X or Y".
# "X | None" is the most common union: a value that might be missing.
def find_age(name: str) -> int | None:
    return ages.get(name)           # dict.get returns None if the key is missing


result = find_age("Zed")
print("find_age('Zed') ->", result)

# A checker FORCES you to handle the None case before using the value:
if result is not None:
    print(result + 1)               # safe: result is definitely an int here
else:
    print("No such person")
# NOTE: this "if result is not None" check is called NARROWING - after it, the
#       checker knows the type is int, not int | None.

# Older code writes the same thing with typing.Optional / typing.Union:
def find_age_old(name: str) -> Optional[int]:   # identical to int | None
    return ages.get(name)


def to_text(value: int | float | str) -> str:
    return str(value)


print(to_text(3), to_text(2.5), to_text("x"))


# =============================================================================
# 5. Any, object AND TYPE ALIASES
# =============================================================================
print()
print("=" * 60)
print("5. Any, object and aliases")
print("=" * 60)

# Any = "turn type checking off for this value". Anything goes, in and out.
def log_anything(value: Any) -> None:
    print("LOG:", value)


# object = "any value, but I'll only use what EVERY object supports".
def describe(value: object) -> str:
    return f"{type(value).__name__}: {value!r}"


log_anything([1, 2])
print(describe(3.14))
# PRO TIP: prefer object over Any when you just pass values through.
#          Any silently disables checking; object keeps you honest.

# A type ALIAS gives a long type a short, meaningful name.
Matrix: TypeAlias = "list[list[float]]"
Inventory = dict[str, int]          # plain assignment works too


def identity(size: int) -> Matrix:
    return [[1.0 if r == c else 0.0 for c in range(size)] for r in range(size)]


stock: Inventory = {"apples": 5}
print(identity(2), stock)


# =============================================================================
# 6. FUNCTIONS AS VALUES: Callable
# =============================================================================
print()
print("=" * 60)
print("6. Callable")
print("=" * 60)


# Callable[[ArgTypes...], ReturnType] describes a function you pass around.
def apply(operation: Callable[[int, int], int], a: int, b: int) -> int:
    return operation(a, b)


print(apply(lambda x, y: x + y, 2, 3))     # 5
print(apply(max, 2, 3))                    # 3


# =============================================================================
# 7. TypedDict: TYPING DICT "SHAPES"
# =============================================================================
print()
print("=" * 60)
print("7. TypedDict")
print("=" * 60)


# Data from JSON arrives as dicts. TypedDict describes which keys exist and the
# type of each value - while it stays a normal dict at runtime.
class User(TypedDict):
    id: int
    name: str
    email: str


def welcome(user: User) -> str:
    return f"Welcome, {user['name']} (#{user['id']})"


ana: User = {"id": 1, "name": "Ana", "email": "ana@example.com"}
print(welcome(ana))
print(type(ana))           # <class 'dict'> - no special object at runtime
# A checker would flag ana["nmae"] as a typo, and a missing "email" key.


# =============================================================================
# 8. GENERICS WITH TypeVar
# =============================================================================
print()
print("=" * 60)
print("8. Generics with TypeVar")
print("=" * 60)

T = TypeVar("T")          # a placeholder for "some type, decided at each call"


def first(items: Sequence[T]) -> T:
    # Whatever type the items are, the result is that same type.
    return items[0]


print(first([10, 20]))      # checker knows this is an int
print(first("hello"))       # ...and this is a str


# A generic CLASS: Stack[int], Stack[str], ...
class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()

    def __len__(self) -> int:
        return len(self._items)


stack: Stack[int] = Stack()
stack.push(1)
stack.push(2)
print("popped", stack.pop(), "- size now", len(stack))
# A checker would reject stack.push("three") because this is a Stack[int].

# A CONSTRAINED TypeVar accepts only the listed types.
# (A BOUND TypeVar, e.g. TypeVar("S", bound=Sequence), accepts a type AND its subclasses.)
Number = TypeVar("Number", int, float)


def double(x: Number) -> Number:
    return x * 2


print(double(4), double(1.5))


# =============================================================================
# 9. PROTOCOLS: "IF IT QUACKS LIKE A DUCK" - BUT CHECKED
# =============================================================================
print()
print("=" * 60)
print("9. Protocol (structural typing)")
print("=" * 60)


# A Protocol lists the methods something must HAVE. Classes don't inherit from
# it - any class with matching methods fits. That's duck typing (Day 34),
# made visible to type checkers.
@runtime_checkable                 # also allow isinstance() checks at runtime
class Drawable(Protocol):
    def draw(self) -> str: ...


class Circle:                      # note: no inheritance from Drawable!
    def draw(self) -> str:
        return "()"


class Square:
    def draw(self) -> str:
        return "[]"


def render(shapes: Iterable[Drawable]) -> str:
    return " ".join(shape.draw() for shape in shapes)


print(render([Circle(), Square(), Circle()]))
print(isinstance(Square(), Drawable))      # True - it has a draw() method
print(isinstance("text", Drawable))        # False
# GOTCHA: runtime isinstance() with a Protocol only checks that the method
#         NAMES exist - not their signatures or return types.


# =============================================================================
# 10. Literal, Final AND NewType
# =============================================================================
print()
print("=" * 60)
print("10. Literal, Final, NewType")
print("=" * 60)


# Literal: only these exact values are allowed.
def set_mode(mode: Literal["r", "w", "a"]) -> str:
    return f"mode set to {mode}"


print(set_mode("w"))              # a checker rejects set_mode("x")

MAX_USERS: Final = 100            # Final: a checker reports any reassignment
print("MAX_USERS =", MAX_USERS)

# NewType: a distinct type for the CHECKER, a plain int at runtime.
UserId = NewType("UserId", int)
OrderId = NewType("OrderId", int)


def cancel_order(order_id: OrderId) -> str:
    return f"order {order_id} cancelled"


print(cancel_order(OrderId(7)))   # cancel_order(UserId(7)) would be flagged


# =============================================================================
# 11. CHECKING YOUR TYPES
# =============================================================================
print()
print("=" * 60)
print("11. Checking types")
print("=" * 60)

# Static checking (recommended): run a type checker over your project.
#     pip install mypy
#     mypy my_project/            or for maximum strictness:   mypy --strict my_project/
# Inside code, reveal_type(x) asks the CHECKER to print what type it inferred.
# At runtime, typing.reveal_type exists from Python 3.11 and just returns x.
if TYPE_CHECKING:
    reveal_type(first([1, 2]))    # mypy prints: Revealed type is "builtins.int"

# Runtime inspection - hints are data you can read:
print(get_type_hints(first))
print(inspect.signature(apply))


# =============================================================================
# 12. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("12. Pro corner")
print("=" * 60)

# PRO TIP: `from __future__ import annotations` (top of this file) stores every
#          hint as a STRING and only evaluates it when someone asks
#          (get_type_hints). Benefits: forward references without quotes and
#          zero import-time cost. That's why the raw __annotations__ are strings:
print("Raw annotations:", greet.__annotations__)

# PRO TIP: TYPE_CHECKING is False at runtime but True for checkers. Use it to
#          import things ONLY for hints - avoiding circular imports and slow imports.
if TYPE_CHECKING:
    from decimal import Decimal   # never actually imported at runtime


def to_money(value: Decimal) -> str:
    return f"${value:.2f}"


# PRO TIP: ParamSpec (3.10+) lets a decorator keep the wrapped function's exact
#          signature, so checkers still validate calls through the decorator.
P = ParamSpec("P")
R = TypeVar("R")


def logged(func: Callable[P, R]) -> Callable[P, R]:
    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"calling {func.__name__}{args}")
        return func(*args, **kwargs)
    return wrapper


@logged
def add(a: int, b: int) -> int:
    return a + b


print(add(2, 3))


# PRO TIP: VARIANCE. list[T] is INVARIANT: a list[bool] is NOT a list[int],
#          because a function taking list[int] could append 5 to your bool list.
#          Read-only Sequence[T] is COVARIANT, so Sequence[bool] fits Sequence[int].
def sum_all(numbers: Sequence[int]) -> int:   # Sequence, not list -> more callers fit
    return sum(numbers)


print(sum_all([True, True, False]))           # bool is a subclass of int -> 2


# PRO TIP: hints aren't enforced, but you CAN enforce simple ones yourself.
#          (Libraries like pydantic or typeguard do this properly.)
def enforce_types(func: Callable[P, R]) -> Callable[P, R]:
    hints = get_type_hints(func)
    signature = inspect.signature(func)

    @functools.wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        bound = signature.bind(*args, **kwargs)
        for name, value in bound.arguments.items():
            expected = hints.get(name)
            if isinstance(expected, type) and not isinstance(value, expected):
                raise TypeError(f"{name} must be {expected.__name__}, got {type(value).__name__}")
        return func(*args, **kwargs)
    return wrapper


@enforce_types
def repeat(text: str, times: int) -> str:
    return text * times


print(repeat("ab", 3))
try:
    repeat("ab", "3")
except TypeError as error:
    print("TypeError:", error)


# PRO TIP: generators get Iterator[T] (or Generator[Yield, Send, Return]).
def countdown(n: int) -> Iterator[int]:
    while n > 0:
        yield n
        n -= 1


print(list(countdown(3)))
# PRO TIP: typing.Self (3.11+) types "returns an instance of this class" in
#          fluent APIs; on 3.10 use typing_extensions.Self or a bound TypeVar.


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- Hints document types for tools and humans; Python doesn't enforce them")
print("- list[int], dict[str, int], tuple[int, ...], X | None")
print("- Callable, TypedDict, TypeVar/Generic, Protocol, Literal, Final, NewType")
print("- mypy/pyright check hints statically; get_type_hints reads them at runtime")
print("\nNext up: Day 40 - Virtual Environments & Packaging!")
