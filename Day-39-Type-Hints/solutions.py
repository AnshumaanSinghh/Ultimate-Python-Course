"""
Day 39 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import functools
import inspect
import math
from collections.abc import Callable, Iterable, Sequence
from typing import Any, Protocol, TypedDict, TypeVar, get_type_hints, runtime_checkable

T = TypeVar("T")


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Annotate a function
# -----------------------------------------------------------------------------
# "radius: float" annotates the parameter, "-> float" the return value.
# math.pi is more precise than typing 3.14 yourself.
def area_of_circle(radius: float) -> float:
    return math.pi * radius ** 2


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Maybe a number
# -----------------------------------------------------------------------------
# "float | None" tells the caller (and the checker) that None is a possible
# result, so they're forced to handle the empty case.
def average(numbers: list[float]) -> float | None:
    if not numbers:                 # an empty list is "falsy"
        return None
    return sum(numbers) / len(numbers)

# PRO VERSION: accept any read-only sequence so tuples work too:
#     def average(numbers: Sequence[float]) -> float | None
# or raise an error instead of returning None, like statistics.mean() does.
# Returning None vs raising is a real API design decision - be consistent.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Typed collections
# -----------------------------------------------------------------------------
def count_words(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}     # annotating the empty dict helps the checker
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

# PRO VERSION: collections.Counter is a dict subclass, so returning it still
# matches dict[str, int]:
#     from collections import Counter
#     return Counter(text.lower().split())


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - TypedDict
# -----------------------------------------------------------------------------
# A TypedDict describes a dict's keys and value types. At runtime Movie(...)
# and {...} are both plain dicts - the checking happens in your editor/mypy.
class Movie(TypedDict):
    title: str
    year: int


def describe_movie(movie: Movie) -> str:
    return f"{movie['title']} ({movie['year']})"

# PRO TIP: use total=False (or NotRequired[...] in 3.11+) for optional keys:
#     class Movie(TypedDict, total=False): rating: float


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A generic function
# -----------------------------------------------------------------------------
# Using the SAME T in all three places links them: if items is Sequence[int],
# default must be an int and the result is an int.
def first_or_default(items: Sequence[T], default: T) -> T:
    return items[0] if items else default

# PRO VERSION: accept any iterable (even generators) with next():
#     def first_or_default(items: Iterable[T], default: T) -> T:
#         return next(iter(items), default)


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Callable
# -----------------------------------------------------------------------------
# Callable[[int], int] = "a function taking one int and returning an int".
def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))

# PRO VERSION: make it generic so it works for any type, not just int:
#     def apply_twice(func: Callable[[T], T], value: T) -> T


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Protocol
# -----------------------------------------------------------------------------
# The protocol only DESCRIBES the required method; "..." is the body because
# there's no implementation here. @runtime_checkable allows isinstance().
@runtime_checkable
class HasArea(Protocol):
    def area(self) -> float: ...


class Square:                       # no inheritance - it just has area()
    def __init__(self, side: float) -> None:
        self.side = side

    def area(self) -> float:
        return self.side ** 2


class Circle:
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2


def total_area(shapes: Iterable[HasArea]) -> float:
    return sum(shape.area() for shape in shapes)

# PRO TIP: protocols shine when you DON'T own the classes. A third-party class
# with an area() method fits HasArea without being modified. Compare with an
# ABC (Day 34), where every class must explicitly inherit from the base.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Enforce hints at runtime
# -----------------------------------------------------------------------------
def validate_types(func: Callable[..., Any]) -> Callable[..., Any]:
    # Do the slow introspection ONCE, when decorating - not on every call.
    hints = get_type_hints(func)
    hints.pop("return", None)               # we don't check return values
    signature = inspect.signature(func)

    @functools.wraps(func)                  # keep __name__, __doc__, ...
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        # bind() maps positional AND keyword arguments to parameter names,
        # exactly like a real call would (and raises TypeError for bad calls).
        bound = signature.bind(*args, **kwargs)
        for name, value in bound.arguments.items():
            expected = hints.get(name)
            # isinstance(expected, type) is True for plain classes like int,
            # and False for things like list[int] or int | None, which we skip.
            if isinstance(expected, type) and not isinstance(value, expected):
                raise TypeError(
                    f"{func.__name__}() argument {name!r} must be {expected.__name__}, "
                    f"not {type(value).__name__}"
                )
        return func(*args, **kwargs)

    return wrapper

# PRO VERSION: real projects use a library instead of rolling their own:
#   - pydantic's @validate_call validates (and converts) arguments
#   - typeguard's @typechecked checks nested types like list[int]
# GOTCHA: bool is a subclass of int, so isinstance(True, int) is True -
# validate_types lets True through for an int parameter.


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# =============================================================================
from typing import get_args, get_origin  # noqa: E402
import collections.abc  # noqa: E402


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


def _test_ex1():
    assert get_type_hints(area_of_circle) == {"radius": float, "return": float}, \
        "annotate as:  def area_of_circle(radius: float) -> float"
    assert abs(area_of_circle(2.0) - 12.566370614359172) < 1e-9, "area_of_circle(2.0) should be about 12.566"


def _test_ex2():
    hints = get_type_hints(average)
    assert hints.get("numbers") == list[float], "numbers should be annotated list[float]"
    assert set(get_args(hints.get("return"))) == {float, type(None)}, "return type should be float | None"
    assert average([1.0, 2.0, 3.0]) == 2.0, "average([1.0, 2.0, 3.0]) should be 2.0"
    assert average([]) is None, "average([]) should be None"


def _test_ex3():
    assert get_type_hints(count_words) == {"text": str, "return": dict[str, int]}, \
        "annotate as:  def count_words(text: str) -> dict[str, int]"
    assert count_words("the cat The hat") == {"the": 2, "cat": 1, "hat": 1}, "words should be lowercased and counted"


def _test_ex4():
    assert get_type_hints(Movie) == {"title": str, "year": int}, "Movie should have keys title: str and year: int"
    assert describe_movie({"title": "Up", "year": 2009}) == "Up (2009)", "describe_movie should return 'Up (2009)'"
    hints = get_type_hints(describe_movie)
    assert hints.get("movie") is Movie and hints.get("return") is str, "annotate:  (movie: Movie) -> str"


def _test_ex5():
    hints = get_type_hints(first_or_default)
    ret = hints.get("return")
    assert isinstance(ret, TypeVar), "the return type should be the type variable T"
    assert hints.get("default") is ret, "default should be annotated T"
    assert get_origin(hints.get("items")) is collections.abc.Sequence and ret in get_args(hints["items"]), \
        "items should be annotated Sequence[T]"
    assert first_or_default([3, 4], 0) == 3, "first_or_default([3, 4], 0) should be 3"
    assert first_or_default([], "none") == "none", "an empty sequence should return the default"


def _test_ex6():
    hints = get_type_hints(apply_twice)
    func_hint = hints.get("func")
    assert get_origin(func_hint) is collections.abc.Callable and get_args(func_hint) == ([int], int), \
        "func should be annotated Callable[[int], int]"
    assert hints.get("value") is int and hints.get("return") is int, "value and the return type should be int"
    assert apply_twice(lambda x: x + 3, 10) == 16, "apply_twice(lambda x: x + 3, 10) should be 16"


def _test_ex7():
    assert Square(2).area() == 4, "Square(2).area() should be 4"
    assert abs(Circle(1).area() - math.pi) < 1e-9, "Circle(1).area() should be pi"
    assert isinstance(Square(2), HasArea), "Square should satisfy HasArea (did you use @runtime_checkable?)"
    assert not isinstance("not a shape", HasArea), "a str should NOT satisfy HasArea (give it an area method)"
    assert HasArea not in Square.__mro__, "Square must not inherit from HasArea - Protocols work structurally"
    assert total_area([Square(2), Square(3)]) == 13, "total_area([Square(2), Square(3)]) should be 13"


def _test_ex8():
    assert callable(validate_types(lambda: None)), "validate_types should return a function"

    @validate_types
    def label(name: str, count: int, extra=None) -> str:
        return f"{count} x {name}"

    assert label("box", 3) == "3 x box", "valid arguments should pass through"
    assert label(name="box", count=3, extra=[1]) == "3 x box", "keyword arguments should work too"
    assert label.__name__ == "label", "use functools.wraps to keep the function's name"
    try:
        label("box", "3")
    except TypeError:
        pass
    else:
        raise AssertionError("label('box', '3') should raise TypeError")


if __name__ == "__main__":
    print("Day 39 - Self-check (solutions)")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Annotate a function", _test_ex1),
        _check("Exercise 2 - Maybe a number", _test_ex2),
        _check("Exercise 3 - Typed collections", _test_ex3),
        _check("Exercise 4 - TypedDict", _test_ex4),
        _check("Exercise 5 - A generic function", _test_ex5),
        _check("Exercise 6 - Callable", _test_ex6),
        _check("Exercise 7 - Protocol", _test_ex7),
        _check("Exercise 8 - Enforce hints at runtime", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
