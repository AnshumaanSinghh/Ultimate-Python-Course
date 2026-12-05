"""
Day 23 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Every exercise works with TEXT (strings), so no files are created.
Tip: io.StringIO(text) turns a string into a file-like object that the
csv module can read, and io.StringIO() can collect written CSV.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

import csv
import io
import json
from datetime import date, datetime


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Parse a CSV string into rows
# -----------------------------------------------------------------------------
def parse_csv(text):
    """Return every row of the CSV text as a list of lists of strings
    (header row included). Quoted fields must be handled correctly.

    >>> parse_csv('a,b\\n1,"x, y"\\n')
    [['a', 'b'], ['1', 'x, y']]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - CSV rows as dictionaries
# -----------------------------------------------------------------------------
def csv_to_dicts(text):
    """Return a list of dicts, one per data row, using the header as keys.

    >>> csv_to_dicts("name,age\\nAna,31\\n")
    [{'name': 'Ana', 'age': '31'}]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Python to pretty JSON
# -----------------------------------------------------------------------------
def to_pretty_json(data):
    """Return `data` as a JSON string indented by 2 spaces with keys sorted.

    >>> print(to_pretty_json({"b": 1, "a": [True, None]}))
    {
      "a": [
        true,
        null
      ],
      "b": 1
    }
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Read a value from JSON text
# -----------------------------------------------------------------------------
def get_field(json_text, key):
    """Parse a JSON object and return the value stored under `key`,
    or None if the key is missing.

    >>> get_field('{"name": "Ana", "age": 31}', "age")
    31
    >>> get_field('{"name": "Ana"}', "email") is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Write dictionaries as CSV text
# -----------------------------------------------------------------------------
def dicts_to_csv(rows, fieldnames):
    """Return CSV text (header first) for a list of dicts, with columns in the
    order given by `fieldnames`. Keys not in fieldnames must be IGNORED.

    >>> dicts_to_csv([{"name": "Ana", "age": 31, "x": 0}], ["name", "age"]).splitlines()
    ['name,age', 'Ana,31']
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Average a CSV column
# -----------------------------------------------------------------------------
def average_column(csv_text, column):
    """Return the average of a numeric column, rounded to 2 decimals.
    Skip rows where the value is blank. Return 0.0 if there are no values.

    >>> average_column("item,price\\na,1.5\\nb,\\nc,2.5\\n", "price")
    2.0
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Serialise dates and sets
# -----------------------------------------------------------------------------
def dumps_with_dates(data):
    """Return compact JSON (json.dumps defaults) with sort_keys=True, where:
      - datetime and date objects become ISO strings (obj.isoformat())
      - sets become SORTED lists
      - any other unsupported type still raises TypeError

    >>> dumps_with_dates({"d": date(2026, 1, 2), "s": {3, 1}})
    '{"d": "2026-01-02", "s": [1, 3]}'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - JSON Lines round trip
# -----------------------------------------------------------------------------
def to_jsonl(records):
    """Return one compact JSON document per line, each line ending in "\\n".

    >>> to_jsonl([{"id": 1}, {"id": 2}])
    '{"id": 1}\\n{"id": 2}\\n'
    """
    pass  # TODO: write your code here


def parse_jsonl(text):
    """Parse JSON Lines text. Return a tuple (records, bad_lines) where
    `records` is a list of parsed values and `bad_lines` is a list of the
    1-based line numbers that were not valid JSON. Blank lines are skipped
    silently (they are neither records nor errors).

    >>> parse_jsonl('{"id": 1}\\n\\nnot json\\n[2]\\n')
    ([{'id': 1}, [2]], [3])
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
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


def _test_ex1():
    result = parse_csv('a,b\n1,"x, y"\n2,z\n')
    assert result == [["a", "b"], ["1", "x, y"], ["2", "z"]], f"got {result!r}"
    assert parse_csv("") == [], "empty text should give []"


def _test_ex2():
    result = csv_to_dicts("name,age\nAna,31\nBen,27\n")
    expected = [{"name": "Ana", "age": "31"}, {"name": "Ben", "age": "27"}]
    assert result == expected, f"expected {expected!r}, got {result!r}"
    assert all(type(row) is dict for row in result), "each row should be a plain dict"


def _test_ex3():
    expected = '{\n  "a": [\n    true,\n    null\n  ],\n  "b": 1\n}'
    result = to_pretty_json({"b": 1, "a": [True, None]})
    assert result == expected, f"expected indent=2 and sorted keys, got {result!r}"


def _test_ex4():
    assert get_field('{"name": "Ana", "age": 31}', "age") == 31, "age should be the int 31"
    assert get_field('{"tags": ["x"]}', "tags") == ["x"], "lists should come back as lists"
    assert get_field('{"name": "Ana"}', "email") is None, "missing key should give None"


def _test_ex5():
    rows = [{"name": "Ana", "age": 31, "x": 0}, {"name": "Smith, J", "age": 45}]
    result = dicts_to_csv(rows, ["name", "age"])
    assert isinstance(result, str), "return a string"
    lines = result.splitlines()
    assert lines == ["name,age", "Ana,31", '"Smith, J",45'], f"got {lines!r}"


def _test_ex6():
    assert average_column("item,price\na,1.5\nb,\nc,2.5\n", "price") == 2.0, "average of 1.5 and 2.5 is 2.0"
    assert average_column("n,v\na,1\nb,2\nc,2\n", "v") == 1.67, "5/3 rounded to 2 decimals is 1.67"
    assert average_column("n,v\na,\n", "v") == 0.0, "no values should give 0.0"


def _test_ex7():
    result = dumps_with_dates({"s": {3, 1}, "d": date(2026, 1, 2)})
    assert result == '{"d": "2026-01-02", "s": [1, 3]}', f"got {result!r}"
    result = dumps_with_dates({"at": datetime(2026, 1, 2, 9, 30)})
    assert result == '{"at": "2026-01-02T09:30:00"}', f"datetime -> isoformat, got {result!r}"
    try:
        dumps_with_dates({"bad": object()})
    except TypeError:
        pass
    else:
        raise AssertionError("other unsupported types should still raise TypeError")


def _test_ex8():
    text = to_jsonl([{"id": 1}, {"id": 2}])
    assert text == '{"id": 1}\n{"id": 2}\n', f"got {text!r}"
    records, bad = parse_jsonl('{"id": 1}\n\nnot json\n[2]\n')
    assert records == [{"id": 1}, [2]], f"records: got {records!r}"
    assert bad == [3], f"bad_lines should be [3], got {bad!r}"
    assert parse_jsonl(to_jsonl([{"a": "b"}])) == ([{"a": "b"}], []), "round trip should work"


if __name__ == "__main__":
    print("Day 23 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Parse a CSV string", _test_ex1),
        _check("Exercise 2 - CSV rows as dictionaries", _test_ex2),
        _check("Exercise 3 - Python to pretty JSON", _test_ex3),
        _check("Exercise 4 - Read a value from JSON", _test_ex4),
        _check("Exercise 5 - Write dicts as CSV", _test_ex5),
        _check("Exercise 6 - Average a CSV column", _test_ex6),
        _check("Exercise 7 - Serialise dates and sets", _test_ex7),
        _check("Exercise 8 - JSON Lines round trip", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
