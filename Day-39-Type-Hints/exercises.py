"""
Day 39 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace the stub with your own code.
   Today the TYPE HINTS are part of the answer - the self-check reads them!
2. Run the file:   python exercises.py
3. Bonus: if you have mypy installed, run   mypy exercises.py   too.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import functools  # noqa: F401  (useful for Exercise 8)
import inspect  # noqa: F401
import math  # noqa: F401
from collections.abc import Callable, Iterable, Sequence  # noqa: F401
from typing import Protocol, TypedDict, TypeVar, get_type_hints, runtime_checkable  # noqa: F401

T = TypeVar("T")   # a ready-made type variable for Exercise 5


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Annotate a function
# Write area_of_circle(radius) that returns pi * radius squared.
# Annotate BOTH the parameter and the return value as float.
#     area_of_circle(1.0) -> 3.14159...
# -----------------------------------------------------------------------------
def area_of_circle(radius):
    pass  # TODO: add the type hints and write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Maybe a number
# Write average(numbers) that returns the mean of a list of floats, or None if
# the list is empty. Annotate it:  numbers is a list of floats, and the return
# type is "float or None".
#     average([1.0, 2.0, 3.0]) -> 2.0
#     average([])              -> None
# -----------------------------------------------------------------------------
def average(numbers):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Typed collections
# Write count_words(text) that counts how often each word appears (lowercase,
# split on whitespace). Annotate: text is a str, it returns a dict of str -> int.
#     count_words("the cat the hat") -> {"the": 2, "cat": 1, "hat": 1}
# -----------------------------------------------------------------------------
def count_words(text):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - TypedDict
# a) Make Movie a TypedDict with two keys: title (str) and year (int).
# b) Write describe_movie(movie: Movie) -> str returning "Title (Year)".
#     describe_movie({"title": "Up", "year": 2009}) -> "Up (2009)"
# -----------------------------------------------------------------------------
class Movie(TypedDict):
    pass  # TODO: declare the keys like dataclass fields:  title: str


def describe_movie(movie):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - A generic function
# Write first_or_default(items, default) that returns the first item, or
# `default` if items is empty. Use the type variable T (defined above) so the
# hints say: items is a Sequence of T, default is a T, and it returns a T.
#     first_or_default([3, 4], 0)  -> 3
#     first_or_default([], "none") -> "none"
# -----------------------------------------------------------------------------
def first_or_default(items, default):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Callable
# Write apply_twice(func, value) that returns func(func(value)).
# Annotate: func takes ONE int and returns an int; value is an int; returns int.
#     apply_twice(lambda x: x + 3, 10) -> 16
# -----------------------------------------------------------------------------
def apply_twice(func, value):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Protocol
# a) Make HasArea a Protocol with one method:  area(self) -> float
#    and decorate it with @runtime_checkable so isinstance() works.
# b) Write classes Square(side) and Circle(radius) with an area() method.
#    They must NOT inherit from HasArea - that's the point of a Protocol!
# c) Write total_area(shapes) -> float that adds up the areas. Annotate shapes
#    as an Iterable of HasArea.
#     total_area([Square(2), Square(3)]) -> 13
# -----------------------------------------------------------------------------
class HasArea(Protocol):
    pass  # TODO


class Square:
    pass  # TODO


class Circle:
    pass  # TODO


def total_area(shapes):
    pass  # TODO


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Enforce hints at runtime
# Write a decorator validate_types that checks each argument against the
# function's type hints when the function is CALLED, and raises TypeError if
# an argument isn't an instance of its annotated type.
# - Only check hints that are plain classes (int, str, ...). Skip the rest.
# - Skip parameters with no hint, and don't check the return value.
# - Keep the wrapped function's name (functools.wraps).
#     @validate_types
#     def label(name: str, count: int, extra=None) -> str: ...
#     label("box", 3)     -> works
#     label("box", "3")   -> TypeError
# Hints: get_type_hints(func), inspect.signature(func).bind(*args, **kwargs)
# -----------------------------------------------------------------------------
def validate_types(func):
    pass  # TODO


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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
    print("Day 39 - Self-check")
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
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
