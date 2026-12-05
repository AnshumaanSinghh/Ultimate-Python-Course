"""
Day 24 - Dates & Times
======================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

NOTE: Most examples use FIXED dates (like 2 December 2026) so the output is
the same every time you run the file. Lines that use "now" or "today" will
print different values on different days - that's expected.
"""

import time
from datetime import date, datetime, time as clock_time, timedelta, timezone

# NOTE: `time` is both a MODULE (import time) and a CLASS inside datetime.
#       We import the class as `clock_time` so the two names don't clash.


# =============================================================================
# 1. date - A CALENDAR DAY
# =============================================================================
print("=" * 60)
print("1. date - a calendar day")
print("=" * 60)

launch = date(2026, 12, 2)                 # year, month, day (in that order)
print("launch:      ", launch)             # 2026-12-02 (ISO format: year-month-day)
print("parts:       ", launch.year, launch.month, launch.day)
print("weekday():   ", launch.weekday())   # 2 -> Monday is 0, so 2 is Wednesday
print("isoweekday():", launch.isoweekday())  # 3 -> Monday is 1 in the ISO system
print("today:       ", date.today())       # changes every day!

# Dates are IMMUTABLE - you can't change them. replace() returns a NEW date.
next_year = launch.replace(year=2027)
print("replace():   ", next_year, "(launch is still", launch, ")")

# GOTCHA: invalid dates raise ValueError right away.
try:
    date(2026, 2, 30)
except ValueError as error:
    print("date(2026, 2, 30) ->", error)


# =============================================================================
# 2. datetime AND time
# =============================================================================
print()
print("=" * 60)
print("2. datetime and time")
print("=" * 60)

meeting = datetime(2026, 12, 2, 14, 30)    # year, month, day, hour, minute
print("meeting:     ", meeting)            # 2026-12-02 14:30:00
print("hour/minute: ", meeting.hour, meeting.minute)
print("date part:   ", meeting.date())     # just the date
print("time part:   ", meeting.time())     # just the clock time

# combine() glues a date and a time together.
opening = datetime.combine(date(2026, 1, 1), clock_time(9, 0))
print("combine():   ", opening)            # 2026-01-01 09:00:00

# Comparisons work just like numbers: earlier < later.
print("opening < meeting?", opening < meeting)   # True


# =============================================================================
# 3. timedelta - A LENGTH OF TIME
# =============================================================================
print()
print("=" * 60)
print("3. timedelta - arithmetic with dates")
print("=" * 60)

christmas = date(2026, 12, 25)
gap = christmas - launch                   # date - date = timedelta
print("christmas - launch:", gap)          # 23 days, 0:00:00
print("just the days:     ", gap.days)     # 23

print("two weeks later:   ", launch + timedelta(weeks=2))   # 2026-12-16
print("100 days earlier:  ", launch - timedelta(days=100))  # 2026-08-24

shift = timedelta(hours=8, minutes=30)
print("shift:             ", shift)                   # 8:30:00
print("in seconds:        ", shift.total_seconds())   # 30600.0
print("meeting + shift:   ", meeting + shift)         # 2026-12-02 23:00:00

# NOTE: timedelta stores only days, seconds and microseconds internally.
#       There's no "months" - a month isn't a fixed length!
# GOTCHA: .seconds is NOT the total - it's only the leftover part of the day.
long_gap = timedelta(days=1, hours=2)
print("long_gap.seconds:        ", long_gap.seconds)          # 7200  (just the 2 hours)
print("long_gap.total_seconds():", long_gap.total_seconds())  # 93600.0 (everything)


# =============================================================================
# 4. FORMATTING - strftime AND f-strings
# =============================================================================
print()
print("=" * 60)
print("4. Formatting dates as text")
print("=" * 60)

# strftime = "string FORMAT time": date -> text, using % codes.
print(meeting.strftime("%Y-%m-%d"))                  # 2026-12-02
print(meeting.strftime("%d/%m/%Y"))                  # 02/12/2026 (day first)
print(meeting.strftime("%A, %d %B %Y"))              # Wednesday, 02 December 2026
print(meeting.strftime("%a %b %d, %I:%M %p"))        # Wed Dec 02, 02:30 PM
print(meeting.strftime("%H:%M:%S"))                  # 14:30:00

# The same codes work inside f-strings after a colon:
print(f"Meeting on {meeting:%d %b} at {meeting:%H:%M}")   # Meeting on 02 Dec at 14:30

# isoformat() gives the international standard format - best for saving.
print("isoformat():", meeting.isoformat())           # 2026-12-02T14:30:00

# GOTCHA: %m = MONTH but %M = MINUTE. Case matters!
print("Oops (%Y-%M-%d):", meeting.strftime("%Y-%M-%d"))   # 2026-30-02  <- minute, not month!

# GOTCHA: "%-d" (no zero padding) works on Linux/macOS but NOT on Windows.
#         A portable way to get "2" instead of "02":
print("Portable day without zero:", f"{meeting.day} {meeting:%B}")   # 2 December


# =============================================================================
# 5. PARSING - strptime AND fromisoformat
# =============================================================================
print()
print("=" * 60)
print("5. Parsing text into dates")
print("=" * 60)

# strptime = "string PARSE time": text -> datetime. The format must match EXACTLY.
parsed = datetime.strptime("02/12/2026 14:30", "%d/%m/%Y %H:%M")
print("strptime():     ", parsed, "->", repr(parsed))

# Need only the date? Call .date() on the result.
print("as a date:      ", datetime.strptime("25 Dec 2026", "%d %b %Y").date())

# ISO strings are the easiest of all:
print("fromisoformat():", date.fromisoformat("2026-12-02"))
print("fromisoformat():", datetime.fromisoformat("2026-12-02T14:30:00"))

# Text that doesn't match raises ValueError - catch it for user input (Day 22).
for text in ["2026-12-02", "02-12-2026", "yesterday"]:
    try:
        print(f"  {text!r:>13} ->", date.fromisoformat(text))
    except ValueError:
        print(f"  {text!r:>13} -> not a valid ISO date")


# =============================================================================
# 6. TIME ZONES - NAIVE VS AWARE
# =============================================================================
print()
print("=" * 60)
print("6. Time zones")
print("=" * 60)

# A NAIVE datetime has no time zone. 14:30... but 14:30 WHERE?
print("meeting.tzinfo:", meeting.tzinfo)        # None -> naive

# An AWARE datetime knows its offset from UTC (Coordinated Universal Time).
now_utc = datetime.now(timezone.utc)            # the RIGHT way to get "now in UTC"
print("now in UTC:    ", now_utc.strftime("%Y-%m-%d %H:%M %Z"))   # changes every run
# GOTCHA: datetime.utcnow() is deprecated since Python 3.12 - it returns a NAIVE
#         value, which other functions then mistake for local time. Avoid it.

# A fixed offset: always the same distance from UTC.
ist_fixed = timezone(timedelta(hours=5, minutes=30), "IST")
print("fixed offset:  ", datetime(2026, 12, 2, 14, 30, tzinfo=ist_fixed))

# Real places change their offset for daylight saving time (DST).
# zoneinfo (Python 3.9+) knows those rules, using the IANA time zone database.
# GOTCHA: Windows does NOT ship that database. Without `pip install tzdata`,
#         ZoneInfo("...") raises ZoneInfoNotFoundError. We catch that and fall
#         back to a fixed offset so this lesson works on every computer.
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def get_zone(name, fallback_hours):
    """Return the real time zone if available, else a fixed-offset stand-in."""
    try:
        return ZoneInfo(name)
    except ZoneInfoNotFoundError:
        print(f"  (tz database missing - using fixed UTC{fallback_hours:+g} for {name})")
        return timezone(timedelta(hours=fallback_hours), name)


new_york = get_zone("America/New_York", -5)
kolkata = get_zone("Asia/Kolkata", 5.5)
tokyo = get_zone("Asia/Tokyo", 9)

# One single instant, shown in three places. astimezone() converts.
call_utc = datetime(2026, 12, 2, 9, 0, tzinfo=timezone.utc)
print("Video call instant (UTC):", call_utc)
for place, zone in [("New York", new_york), ("Kolkata", kolkata), ("Tokyo", tokyo)]:
    local = call_utc.astimezone(zone)
    print(f"  {place:<9} {local:%Y-%m-%d %H:%M} (UTC{local:%z})")

# GOTCHA: you can't compare naive and aware datetimes.
try:
    print(meeting < call_utc)
except TypeError as error:
    print("naive < aware ->", error)

# NOTE: Golden rule - STORE times in UTC, CONVERT to local only for display.


# =============================================================================
# 7. THE time MODULE
# =============================================================================
print()
print("=" * 60)
print("7. The time module")
print("=" * 60)

# time.time(): seconds since the "Unix epoch" (1 Jan 1970, 00:00 UTC).
stamp = time.time()
print("time.time() is about", round(stamp), "seconds since 1970")
print("as a datetime:       ", datetime.fromtimestamp(stamp, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC"))

# time.perf_counter(): the best clock for MEASURING how long something takes.
start = time.perf_counter()
total = sum(range(1_000_000))          # some work to measure
time.sleep(0.05)                       # pause for 0.05 seconds (50 milliseconds)
elapsed = time.perf_counter() - start
print(f"work + sleep took about {elapsed:.2f} seconds")   # roughly 0.05-0.15

# PRO TIP: perf_counter() and monotonic() never go backwards, even if the
#          computer's clock is adjusted. time.time() can jump - never use it
#          to measure durations or timeouts.


# =============================================================================
# 8. PRO CORNER
# =============================================================================
print()
print("=" * 60)
print("8. Pro corner")
print("=" * 60)

# PRO TIP: DST "wall clock" arithmetic. In America/New_York, clocks jump from
#          02:00 to 03:00 on 8 March 2026. Adding 24 hours to a local time keeps
#          the CLOCK time, but only 23 real hours pass.
if isinstance(new_york, ZoneInfo):
    before = datetime(2026, 3, 7, 12, 0, tzinfo=new_york)
    after = before + timedelta(hours=24)
    real_gap = after.astimezone(timezone.utc) - before.astimezone(timezone.utc)
    print("before:", before, " after:", after)
    print("real time that passed:", real_gap)          # 23:00:00
    # PRO TIP: fold=1 picks the SECOND 01:30 when clocks fall back (PEP 495).
    first = datetime(2026, 11, 1, 1, 30, tzinfo=new_york)
    second = first.replace(fold=1)
    print("fold=0 offset:", first.strftime("%z"), " fold=1 offset:", second.strftime("%z"))
else:
    print("(Skipping DST demo - install `tzdata` to see real daylight saving rules.)")

# PRO TIP: ISO calendar weeks. The ISO year can differ from the calendar year!
print("2026-12-31 isocalendar():", tuple(date(2026, 12, 31).isocalendar()))   # (2026, 53, 4)
print("2027-01-01 isocalendar():", tuple(date(2027, 1, 1).isocalendar()))     # (2026, 53, 5)

# PRO TIP: the calendar module answers "last day of month" and leap years.
import calendar

print("Days in Feb 2028:", calendar.monthrange(2028, 2)[1])   # 29 (leap year)
print("Is 2100 a leap year?", calendar.isleap(2100))          # False (divisible by 100, not 400)

# PRO TIP: aware timestamps round-trip safely; naive ones assume LOCAL time.
instant = datetime(2026, 12, 2, 9, 0, tzinfo=timezone.utc)
ts = instant.timestamp()
print("timestamp round trip:", datetime.fromtimestamp(ts, tz=timezone.utc) == instant)   # True

# PRO TIP: Python 3.11+ fromisoformat understands a trailing "Z" (Zulu = UTC).
#          On 3.10, replace it first - this line works on both.
print("Parsing 'Z':", datetime.fromisoformat("2026-12-02T09:00:00Z".replace("Z", "+00:00")))


# =============================================================================
# RECAP
# =============================================================================
print()
print("=" * 60)
print("Recap - today you learned:")
print("=" * 60)
print("- date, time and datetime hold moments; timedelta holds durations")
print("- strftime formats dates as text; strptime/fromisoformat parse text")
print("- Naive datetimes have no zone; aware ones do - prefer aware, in UTC")
print("- zoneinfo handles real zones (install tzdata on Windows)")
print("- Use time.perf_counter() to measure how long code takes")
print("\nNext up: Day 25 - Regular Expressions.")
