"""
Day 23 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import csv
import io
import json
from datetime import date, datetime


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Parse a CSV string into rows
# -----------------------------------------------------------------------------
def parse_csv(text):
    """Return every row of the CSV text as a list of lists of strings."""
    # io.StringIO makes the string behave like an open file, which is exactly
    # what csv.reader expects. csv.reader understands quoted fields, so
    # "x, y" stays ONE value. list() pulls every row out of the reader.
    return list(csv.reader(io.StringIO(text)))


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - CSV rows as dictionaries
# -----------------------------------------------------------------------------
def csv_to_dicts(text):
    """Return a list of dicts, one per data row, using the header as keys."""
    # DictReader uses the first row as keys automatically.
    # NOTE: since Python 3.8 each row is a plain dict (it used to be an
    #       OrderedDict). dict(row) makes that explicit and future-proof.
    return [dict(row) for row in csv.DictReader(io.StringIO(text))]


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Python to pretty JSON
# -----------------------------------------------------------------------------
def to_pretty_json(data):
    """Return `data` as a JSON string indented by 2 spaces with keys sorted."""
    # indent=2 adds new lines and 2 spaces per level.
    # sort_keys=True makes the output deterministic - great for diffs and tests.
    return json.dumps(data, indent=2, sort_keys=True)


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Read a value from JSON text
# -----------------------------------------------------------------------------
def get_field(json_text, key):
    """Parse a JSON object and return data[key], or None if missing."""
    data = json.loads(json_text)    # JSON text -> Python dict
    return data.get(key)            # .get returns None instead of raising KeyError


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Write dictionaries as CSV text
# -----------------------------------------------------------------------------
def dicts_to_csv(rows, fieldnames):
    """Return CSV text (header first) for a list of dicts."""
    buffer = io.StringIO()     # collects the written text in memory
    # extrasaction="ignore" skips keys that aren't in fieldnames.
    # Without it, DictWriter raises ValueError on the extra "x" key.
    writer = csv.DictWriter(buffer, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)     # quoting of "Smith, J" happens automatically
    return buffer.getvalue()

# NOTE: csv writes "\r\n" line endings by default (that's what RFC 4180 says).
#       That's why we compare with .splitlines(), which understands both.
# PRO VERSION: pass lineterminator="\n" to DictWriter if you need Unix endings.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Average a CSV column
# -----------------------------------------------------------------------------
def average_column(csv_text, column):
    """Return the average of a numeric column, rounded to 2 decimals."""
    values = []
    for row in csv.DictReader(io.StringIO(csv_text)):
        raw = row[column].strip()     # remove stray spaces
        if raw:                       # an empty string is falsy -> skipped
            values.append(float(raw)) # CSV gives text; convert to a number
    if not values:                    # avoid dividing by zero
        return 0.0
    return round(sum(values) / len(values), 2)

# PRO VERSION: statistics.fmean is fast and clear for floats:
#     from statistics import fmean
#     vals = [float(r[column]) for r in csv.DictReader(io.StringIO(csv_text)) if r[column].strip()]
#     return round(fmean(vals), 2) if vals else 0.0


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Serialise dates and sets
# -----------------------------------------------------------------------------
def _encode_extra(obj):
    """The default= hook: json calls this for objects it can't handle."""
    # datetime is a SUBCLASS of date, so one isinstance check covers both,
    # and each class's own isoformat() produces the right format.
    if isinstance(obj, date):
        return obj.isoformat()
    if isinstance(obj, (set, frozenset)):
        return sorted(obj)        # sets have no order; sorting makes output stable
    # Raising TypeError keeps json's normal behaviour for unknown types.
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def dumps_with_dates(data):
    """Return compact JSON with sorted keys, handling dates and sets."""
    return json.dumps(data, default=_encode_extra, sort_keys=True)

# PRO VERSION: a JSONEncoder subclass is reusable across a whole project:
#     class AppEncoder(json.JSONEncoder):
#         def default(self, obj):
#             if isinstance(obj, date):
#                 return obj.isoformat()
#             if isinstance(obj, (set, frozenset)):
#                 return sorted(obj)
#             return super().default(obj)   # raises the standard TypeError
#     json.dumps(data, cls=AppEncoder, sort_keys=True)
# GOTCHA: sorted() fails on sets of mixed types ({1, "a"}). For those you'd
#         sort with key=repr or just use list(obj) if order doesn't matter.


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - JSON Lines round trip
# -----------------------------------------------------------------------------
def to_jsonl(records):
    """Return one compact JSON document per line, each line ending in "\\n"."""
    # json.dumps never emits a raw newline (newlines inside strings become
    # the two characters \n), so each record is guaranteed to fit on one line.
    return "".join(json.dumps(record) + "\n" for record in records)


def parse_jsonl(text):
    """Parse JSON Lines text into (records, bad_line_numbers)."""
    records, bad_lines = [], []
    # enumerate(..., start=1) gives human-friendly 1-based line numbers.
    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue                          # blank line: skip silently
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:          # EAFP style from Day 22
            bad_lines.append(line_number)
    return records, bad_lines

# PRO TIP: with a real file, iterate the file object itself - it yields one
#          line at a time, so even a 50 GB .jsonl file uses almost no memory:
#     with open(path, encoding="utf-8") as f:
#         for line_number, line in enumerate(f, start=1): ...


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 23 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
