"""
Day 24 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

from datetime import date, datetime, timedelta, timezone


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Days between two dates
# -----------------------------------------------------------------------------
def days_between(first, second):
    """Return the positive number of days between two dates."""
    # date - date gives a timedelta; .days is its whole-day count.
    # abs() makes the answer positive whichever date comes first.
    return abs((second - first).days)


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Format a date nicely
# -----------------------------------------------------------------------------
def pretty_date(d):
    """Return the date formatted like 'Wednesday, 02 December 2026'."""
    # %A = full weekday, %d = zero-padded day, %B = full month, %Y = 4-digit year
    return d.strftime("%A, %d %B %Y")

# PRO VERSION: the same codes work in an f-string:  f"{d:%A, %d %B %Y}"
# GOTCHA: %A and %B use the current LOCALE. Python starts in the "C" locale
#         (English names) unless your program calls locale.setlocale().


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Parse a DD/MM/YYYY date
# -----------------------------------------------------------------------------
def parse_dmy(text):
    """Turn text like '25/12/2026' into a date object."""
    # strip() removes surrounding spaces so the format matches exactly.
    # strptime returns a datetime; .date() keeps just the calendar part.
    return datetime.strptime(text.strip(), "%d/%m/%Y").date()


# -----------------------------------------------------------------------------
# Exercise 4 🟡 - Age on a given day
# -----------------------------------------------------------------------------
def age_on(birthday, on_day):
    """Return full years of age on `on_day`."""
    years = on_day.year - birthday.year
    # Tuples compare item by item: (month, day) tells us whether this year's
    # birthday has happened yet. If not, they're one year younger.
    if (on_day.month, on_day.day) < (birthday.month, birthday.day):
        years -= 1
    return years

# PRO VERSION: booleans are ints (True == 1), so this is a common one-liner:
#     return on_day.year - birthday.year - ((on_day.month, on_day.day) < (birthday.month, birthday.day))
# GOTCHA: dividing (on_day - birthday).days by 365.25 is WRONG near birthdays -
#         leap years make the fractional year drift by a day.


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Next weekday
# -----------------------------------------------------------------------------
def next_weekday(d, weekday):
    """Return the first date strictly after `d` that falls on `weekday`."""
    # How many days ahead is the target? % 7 wraps around the week.
    days_ahead = (weekday - d.weekday()) % 7
    # 0 means "today is that weekday" - but we want the NEXT one.
    if days_ahead == 0:
        days_ahead = 7
    return d + timedelta(days=days_ahead)

# PRO VERSION: (weekday - d.weekday() - 1) % 7 + 1 maps 0 to 7 in one step:
#     return d + timedelta(days=(weekday - d.weekday() - 1) % 7 + 1)


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Human-friendly durations
# -----------------------------------------------------------------------------
def format_duration(seconds):
    """Format seconds as 'Hh MMm SSs'."""
    # divmod(a, b) returns (a // b, a % b) - the quotient AND the remainder.
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    # :02d pads with zeros to 2 digits (Day 5 format specifiers).
    return f"{hours}h {minutes:02d}m {secs:02d}s"

# GOTCHA: str(timedelta(seconds=90000)) gives '1 day, 1:00:00' - it rolls hours
#         into days, which is why we do the maths ourselves.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Local time to UTC
# -----------------------------------------------------------------------------
def to_utc(local_naive, offset_hours):
    """Interpret a naive local time at a fixed UTC offset and convert to UTC."""
    # 1. Describe the place as a fixed-offset time zone.
    zone = timezone(timedelta(hours=offset_hours))
    # 2. ATTACH that zone to the naive value. replace() doesn't move the clock -
    #    it just says "this 12:00 was read in that zone".
    aware_local = local_naive.replace(tzinfo=zone)
    # 3. CONVERT to UTC. astimezone() changes the clock reading, not the instant.
    return aware_local.astimezone(timezone.utc)

# GOTCHA: replace(tzinfo=...) LABELS a time; astimezone(...) CONVERTS it.
#         Mixing them up is the #1 time-zone bug.
# GOTCHA: never use replace(tzinfo=ZoneInfo(...)) with the old third-party
#         pytz library - it picks a wrong historical offset. (zoneinfo is fine.)


# -----------------------------------------------------------------------------
# Exercise 8 🔴 - Count business days fast
# -----------------------------------------------------------------------------
def business_days(start, end):
    """Count Monday-Friday dates in [start, end), in O(1) time."""
    total_days = (end - start).days
    if total_days <= 0:
        return 0
    # Every full week contains exactly 5 weekdays - no loop needed for those.
    full_weeks, extra_days = divmod(total_days, 7)
    count = full_weeks * 5
    # At most 6 leftover days: check each one's weekday.
    first_weekday = start.weekday()
    for offset in range(extra_days):
        if (first_weekday + offset) % 7 < 5:   # 0-4 = Mon-Fri
            count += 1
    return count

# Simple O(n) version - correct, but loops 146,000 times for 400 years:
#     return sum(1 for i in range(max(0, (end - start).days))
#                if (start + timedelta(days=i)).weekday() < 5)
# PRO TIP: real business-day logic also needs holidays. A common approach is
#          weekdays_count - number of holiday dates that fall on weekdays in
#          the range (check membership in a set for O(1) lookups - Day 12).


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
    print("Day 24 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
