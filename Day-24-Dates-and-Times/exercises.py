"""
Day 24 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

NOTE: Every function receives its dates as ARGUMENTS - never call
date.today() or datetime.now() inside them. That keeps the results the same
on every day you run the checks (and is a great habit for testable code).

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge
"""

from datetime import date, datetime, timedelta, timezone


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Days between two dates
# -----------------------------------------------------------------------------
def days_between(first, second):
    """Return the number of days between two dates, always as a positive int
    (or 0), no matter which date comes first.

    >>> days_between(date(2026, 12, 2), date(2026, 12, 25))
    23
    >>> days_between(date(2026, 12, 25), date(2026, 12, 2))
    23
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Format a date nicely
# -----------------------------------------------------------------------------
def pretty_date(d):
    """Return the date formatted like 'Wednesday, 02 December 2026'.

    >>> pretty_date(date(2026, 12, 2))
    'Wednesday, 02 December 2026'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Parse a DD/MM/YYYY date
# -----------------------------------------------------------------------------
def parse_dmy(text):
    """Turn text like '25/12/2026' (day/month/year) into a date object.
    Surrounding spaces should be ignored.

    >>> parse_dmy("25/12/2026")
    datetime.date(2026, 12, 25)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Age on a given day
# -----------------------------------------------------------------------------
def age_on(birthday, on_day):
    """Return how many full years old someone born on `birthday` is on `on_day`.
    Their age only goes up ON (or after) their birthday each year.

    >>> age_on(date(2000, 6, 15), date(2026, 6, 14))
    25
    >>> age_on(date(2000, 6, 15), date(2026, 6, 15))
    26
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Next weekday
# -----------------------------------------------------------------------------
def next_weekday(d, weekday):
    """Return the first date STRICTLY AFTER `d` that falls on `weekday`
    (0 = Monday ... 6 = Sunday).

    >>> next_weekday(date(2026, 12, 2), 4)   # Wed -> next Friday
    datetime.date(2026, 12, 4)
    >>> next_weekday(date(2026, 12, 2), 2)   # Wed -> NEXT Wednesday, not today
    datetime.date(2026, 12, 9)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Human-friendly durations
# -----------------------------------------------------------------------------
def format_duration(seconds):
    """Format a whole number of seconds as 'Hh MMm SSs' (minutes and seconds
    zero-padded to 2 digits). Hours can be any size.

    >>> format_duration(7509)
    '2h 05m 09s'
    >>> format_duration(59)
    '0h 00m 59s'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Local time to UTC
# -----------------------------------------------------------------------------
def to_utc(local_naive, offset_hours):
    """`local_naive` is a NAIVE datetime read off a clock in a place that is
    `offset_hours` ahead of UTC (can be negative or fractional, e.g. 5.5).
    Return the same instant as an AWARE datetime in UTC.

    >>> to_utc(datetime(2026, 6, 1, 12, 0), 5.5)
    datetime.datetime(2026, 6, 1, 6, 30, tzinfo=datetime.timezone.utc)
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Count business days fast
# -----------------------------------------------------------------------------
def business_days(start, end):
    """Count weekdays (Monday-Friday) from `start` (included) up to `end`
    (NOT included). Return 0 if end <= start.

    Pro challenge: make it fast for huge ranges - avoid looping over every
    single day (the self-check tries a range of 400 years!).

    >>> business_days(date(2026, 11, 30), date(2026, 12, 7))  # Mon -> next Mon
    5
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
    assert days_between(date(2026, 12, 2), date(2026, 12, 25)) == 23, "2 Dec -> 25 Dec is 23 days"
    assert days_between(date(2026, 12, 25), date(2026, 12, 2)) == 23, "order shouldn't matter"
    assert days_between(date(2028, 2, 28), date(2028, 3, 1)) == 2, "2028 is a leap year: 2 days"
    assert days_between(date(2026, 1, 1), date(2026, 1, 1)) == 0, "same day is 0"


def _test_ex2():
    assert pretty_date(date(2026, 12, 2)) == "Wednesday, 02 December 2026", f"got {pretty_date(date(2026, 12, 2))!r}"
    assert pretty_date(date(2027, 1, 9)) == "Saturday, 09 January 2027", "day should be zero-padded"


def _test_ex3():
    assert parse_dmy("25/12/2026") == date(2026, 12, 25), "should return date(2026, 12, 25)"
    assert parse_dmy("  01/02/2027 ") == date(2027, 2, 1), "ignore spaces; day comes FIRST"
    assert type(parse_dmy("01/02/2027")) is date, "return a date, not a datetime"


def _test_ex4():
    born = date(2000, 6, 15)
    assert age_on(born, date(2026, 6, 14)) == 25, "day before the birthday -> 25"
    assert age_on(born, date(2026, 6, 15)) == 26, "on the birthday -> 26"
    assert age_on(born, date(2026, 12, 31)) == 26, "later that year -> 26"
    assert age_on(date(2004, 2, 29), date(2026, 2, 28)) == 21, "leap-day baby on 28 Feb -> 21"


def _test_ex5():
    assert next_weekday(date(2026, 12, 2), 4) == date(2026, 12, 4), "Wed -> Fri 4 Dec"
    assert next_weekday(date(2026, 12, 2), 2) == date(2026, 12, 9), "same weekday -> one week later"
    assert next_weekday(date(2026, 12, 2), 0) == date(2026, 12, 7), "Wed -> Mon 7 Dec"
    assert next_weekday(date(2026, 12, 31), 6) == date(2027, 1, 3), "should cross into the new year"


def _test_ex6():
    assert format_duration(7509) == "2h 05m 09s", f"got {format_duration(7509)!r}"
    assert format_duration(59) == "0h 00m 59s", f"got {format_duration(59)!r}"
    assert format_duration(90000) == "25h 00m 00s", "hours can go past 24"


def _test_ex7():
    result = to_utc(datetime(2026, 6, 1, 12, 0), 5.5)
    assert result == datetime(2026, 6, 1, 6, 30, tzinfo=timezone.utc), f"got {result!r}"
    assert result.tzinfo is not None and result.utcoffset() == timedelta(0), "result must be AWARE and in UTC"
    result = to_utc(datetime(2026, 12, 31, 22, 0), -5)
    assert result == datetime(2027, 1, 1, 3, 0, tzinfo=timezone.utc), "negative offsets move forward in UTC"


def _test_ex8():
    import time

    assert business_days(date(2026, 11, 30), date(2026, 12, 7)) == 5, "Mon -> next Mon is 5"
    assert business_days(date(2026, 12, 5), date(2026, 12, 7)) == 0, "Sat -> Mon is 0"
    assert business_days(date(2026, 12, 2), date(2026, 12, 2)) == 0, "empty range is 0"
    assert business_days(date(2026, 12, 9), date(2026, 12, 2)) == 0, "end before start is 0"
    assert business_days(date(2026, 12, 4), date(2026, 12, 9)) == 3, "Fri, Mon, Tue -> 3"
    big = business_days(date(1800, 1, 1), date(2200, 1, 1))
    assert big == 104355, f"1800-01-01 to 2200-01-01 should be 104355, got {big}"
    # Speed check over ~3.6 million days: looping day by day takes seconds,
    # counting whole weeks takes microseconds, so 0.5 s is a generous limit.
    start = time.perf_counter()
    huge = business_days(date(1, 1, 1), date(9999, 12, 31))
    took = time.perf_counter() - start
    assert huge == 2608614, f"0001-01-01 to 9999-12-31 should be 2608614, got {huge}"
    assert took < 0.5, f"took {took:.2f}s - try counting whole weeks instead of looping every day"


if __name__ == "__main__":
    print("Day 24 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Days between two dates", _test_ex1),
        _check("Exercise 2 - Format a date nicely", _test_ex2),
        _check("Exercise 3 - Parse a DD/MM/YYYY date", _test_ex3),
        _check("Exercise 4 - Age on a given day", _test_ex4),
        _check("Exercise 5 - Next weekday", _test_ex5),
        _check("Exercise 6 - Human-friendly durations", _test_ex6),
        _check("Exercise 7 - Local time to UTC", _test_ex7),
        _check("Exercise 8 - Count business days fast", _test_ex8),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
