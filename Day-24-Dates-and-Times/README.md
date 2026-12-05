# Day 24 - Dates & Times

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~60 min · Level: 🟡 Intermediate

[⬅️ Day 23 - CSV & JSON](../Day-23-CSV-and-JSON/README.md) · [🏠 Course Home](../README.md) · [Day 25 - Regular Expressions ➡️](../Day-25-Regular-Expressions/README.md)

---

## 🎯 What you'll learn today

- The four main types in `datetime`: `date`, `time`, `datetime` and `timedelta`
- Doing arithmetic with dates ("30 days from now", "how many days until...")
- Formatting dates as text with `strftime` and parsing text with `strptime` / `fromisoformat`
- The difference between **naive** and **aware** datetimes
- Working with time zones using `timezone.utc` and `zoneinfo`
- Measuring time with the `time` module (`time.time`, `perf_counter`, `sleep`)

---

## 📖 Lesson

### 1. `date`: a calendar day

```python
from datetime import date

launch = date(2026, 12, 2)        # year, month, day
print(launch)                     # 2026-12-02
print(launch.year, launch.month, launch.day)
print(launch.weekday())           # 2  (Monday = 0 ... Sunday = 6)
print(date.today())               # today's date (changes every day!)
```

Dates are **immutable**. To "change" one, make a new one with `replace()`:
`launch.replace(year=2027)`.

### 2. `datetime` and `time`

A `datetime` is a date **plus** a time of day. A `time` is just the clock part.

```python
from datetime import datetime, time

meeting = datetime(2026, 12, 2, 14, 30)     # 2026-12-02 14:30:00
print(meeting.hour, meeting.minute)         # 14 30
print(meeting.date(), meeting.time())       # 2026-12-02 14:30:00
print(datetime.combine(date(2026, 1, 1), time(9, 0)))   # 2026-01-01 09:00:00
```

### 3. `timedelta`: a length of time

Subtracting two dates gives a `timedelta`. Adding a `timedelta` to a date
moves it forward.

```python
from datetime import timedelta

deadline = date(2026, 12, 25)
print(deadline - date(2026, 12, 2))           # 23 days, 0:00:00
print((deadline - date(2026, 12, 2)).days)    # 23
print(date(2026, 12, 2) + timedelta(weeks=2)) # 2026-12-16

shift = timedelta(hours=8, minutes=30)
print(shift.total_seconds())                  # 30600.0
```

> `timedelta` has no "months" or "years", because months have different lengths.
> For "one month later" you decide the rule yourself (or use the third-party `dateutil`).

### 4. Formatting dates: `strftime`

`strftime` ("string format time") turns a date into text using `%` codes:

| Code | Meaning | Example |
|------|---------|---------|
| `%Y` | 4-digit year | `2026` |
| `%m` / `%d` | zero-padded month / day | `12` / `02` |
| `%B` / `%b` | month name / short | `December` / `Dec` |
| `%A` / `%a` | weekday name / short | `Wednesday` / `Wed` |
| `%H` / `%I` | hour (24h / 12h) | `14` / `02` |
| `%M` / `%S` | minute / second | `30` / `05` |
| `%p` | AM/PM | `PM` |

```python
print(meeting.strftime("%A, %d %B %Y at %H:%M"))   # Wednesday, 02 December 2026 at 14:30
print(f"{meeting:%d/%m/%Y}")                        # 02/12/2026  (same codes work in f-strings!)
print(meeting.isoformat())                          # 2026-12-02T14:30:00
```

### 5. Parsing text: `strptime` and `fromisoformat`

`strptime` ("string **p**arse time") is the reverse. You give the text and the
format it's in:

```python
datetime.strptime("02/12/2026 14:30", "%d/%m/%Y %H:%M")   # datetime(2026, 12, 2, 14, 30)
date.fromisoformat("2026-12-02")                          # date(2026, 12, 2)
```

If the text doesn't match, you get a `ValueError`.

### 6. Time zones: naive vs aware

- A **naive** datetime has no time zone (`tzinfo is None`). "14:30" where? Nobody knows.
- An **aware** datetime knows its offset from UTC.

```python
from datetime import timezone

now_utc = datetime.now(timezone.utc)       # aware, in UTC  ✅
# datetime.utcnow()                        # ❌ deprecated in 3.12 - returns a NAIVE value
```

For real places, use `zoneinfo` (Python 3.9+). It knows daylight-saving rules:

```python
from zoneinfo import ZoneInfo

kolkata = ZoneInfo("Asia/Kolkata")
meeting_utc = datetime(2026, 12, 2, 9, 0, tzinfo=timezone.utc)
print(meeting_utc.astimezone(kolkata))     # 2026-12-02 14:30:00+05:30
```

> ⚠️ **Windows note:** `zoneinfo` reads the IANA time zone database. Linux and macOS
> ship it, but **Windows doesn't**, so `ZoneInfo("Asia/Kolkata")` raises
> `ZoneInfoNotFoundError` unless you `pip install tzdata`. Today's lesson catches
> that error and falls back to a fixed offset so it runs everywhere.

**Golden rule:** store and compute in **UTC**, and convert to local time only
when you show it to a human.

### 7. The `time` module

```python
import time

time.time()          # seconds since 1 Jan 1970 UTC (the "Unix epoch"), as a float
time.sleep(0.5)      # pause for half a second
start = time.perf_counter()   # high-resolution clock for MEASURING durations
...
elapsed = time.perf_counter() - start
```

Use `perf_counter()` (not `time.time()`) to time code. It never jumps backwards
when the system clock is adjusted.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Comparing naive and aware datetimes | `TypeError: can't compare offset-naive and offset-aware datetimes` | Make both aware (preferably UTC) |
| Using `datetime.utcnow()` | Deprecated (3.12+) and returns a *naive* value that looks local | `datetime.now(timezone.utc)` |
| Mixing up `%m` (month) and `%M` (minute) | Dates like `2026-30-02` | Codes are case-sensitive. Check the table. |
| `strptime` format doesn't match text exactly | `ValueError: time data ... does not match format` | Every character, including `/` and spaces, must match |
| Using `%-d` for "2" instead of "02" | Works on Linux/macOS, **crashes on Windows** | Use `f"{d.day}"` or `.lstrip("0")` |
| Adding "1 month" with `timedelta(days=30)` | Drifts and lands on wrong days | Decide on a rule (e.g. clamp to month end) or use `dateutil.relativedelta` |
| Using `time.time()` to benchmark | Results jump if the clock syncs | `time.perf_counter()` |

---

## 🧠 Pro Corner

**Fixed offsets vs real zones.** `timezone(timedelta(hours=-5))` is always UTC-5.
`ZoneInfo("America/New_York")` is UTC-5 in winter and UTC-4 in summer. Use real
zones for anything human-scheduled. Offsets are fine for *recording* an instant.

**DST gaps and folds (PEP 495).** When clocks spring forward, local times like
02:30 *don't exist*. When they fall back, 01:30 happens *twice*. Python
disambiguates with the `fold` attribute: `fold=0` is the first occurrence,
`fold=1` the second. Arithmetic on aware datetimes in the *same* zone is
"wall-clock" arithmetic. Adding `timedelta(hours=24)` across a DST change gives
the same clock time the next day, which is 23 or 25 real hours later. For true
elapsed time, convert to UTC first, do the maths, then convert back.

**Timestamps.** `dt.timestamp()` on a *naive* datetime assumes **local** time,
a classic source of off-by-hours bugs on servers. Always use aware datetimes:
`datetime.fromtimestamp(ts, tz=timezone.utc)`.

**ISO 8601 everywhere.** `isoformat()` / `fromisoformat()` are fast and
unambiguous. Since Python 3.11, `fromisoformat` accepts most ISO 8601 strings,
including a trailing `Z`. On 3.10, replace `"Z"` with `"+00:00"` first.

**ISO weeks.** `date.isocalendar()` returns `(year, week, weekday)`. The ISO year
can differ from the calendar year around New Year (2026-12-31 might be in week
53 or week 1 of the next year).

**Clocks in the `time` module:**

| Function | Use for |
|----------|---------|
| `time.time()` | Wall-clock "now" as a Unix timestamp |
| `time.monotonic()` | Timeouts and intervals. Never goes backwards. |
| `time.perf_counter()` | Benchmarks. Highest resolution. |
| `time.process_time()` | CPU time of this process (excludes sleep) |
| `time.time_ns()` | Integer nanoseconds, with no float rounding |

**Testing time-dependent code.** Never call `datetime.now()` deep inside your
logic. Pass "now" in as a parameter (dependency injection), or patch it in tests
(Day 41). Every exercise today takes its dates as arguments for this reason.

**The `calendar` module** gives month grids (`calendar.month(2026, 12)`), leap
years (`calendar.isleap`) and `monthrange(year, month)` for "last day of month".

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run `python exercises.py`.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Days between two dates | 🟢 |
| 2 | Format a date nicely | 🟢 |
| 3 | Parse a DD/MM/YYYY date | 🟢 |
| 4 | Age on a given day | 🟡 |
| 5 | Next weekday | 🟡 |
| 6 | Human-friendly durations | 🟡 |
| 7 | Local time to UTC | 🔴 |
| 8 | Count business days fast | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between a naive and an aware datetime?</b></summary>

A naive datetime has `tzinfo=None`. It's just a calendar date and clock reading,
with no link to a real instant. An aware datetime has a `tzinfo` that defines its
UTC offset, so it represents an exact moment. You can't compare or subtract
naive and aware values.
</details>

<details>
<summary><b>Q2. Why is <code>datetime.utcnow()</code> deprecated?</b></summary>

It returns a *naive* datetime holding UTC values. Many functions (like
`.timestamp()` and `.astimezone()`) treat naive values as **local** time, which
silently produces wrong results. `datetime.now(timezone.utc)` returns an aware
value instead.
</details>

<details>
<summary><b>Q3. How do you measure how long some code takes?</b></summary>

Use `time.perf_counter()` before and after (or the `timeit` module for small
snippets, see Day 49). It's monotonic and high-resolution, unlike `time.time()`.
</details>

<details>
<summary><b>Q4. How should an application store timestamps?</b></summary>

In UTC, as aware datetimes or ISO 8601 strings with an offset (or as epoch
seconds). Convert to the user's time zone only for display, using a real IANA
zone so daylight saving is handled.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can create dates and datetimes and do arithmetic with `timedelta`
- [ ] I can format with `strftime` and parse with `strptime` / `fromisoformat`
- [ ] I know why naive datetimes are dangerous and use `datetime.now(timezone.utc)`
- [ ] I know `zoneinfo` needs `tzdata` on Windows
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenges

---

## 📚 Further reading

- [`datetime` - Basic date and time types](https://docs.python.org/3/library/datetime.html)
- [`strftime` and `strptime` format codes](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes)
- [`zoneinfo` - IANA time zone support](https://docs.python.org/3/library/zoneinfo.html)
- [`time` - Time access and conversions](https://docs.python.org/3/library/time.html)
- [PEP 495 - Local Time Disambiguation](https://peps.python.org/pep-0495/)

---

[⬅️ Day 23](../Day-23-CSV-and-JSON/README.md) · [🏠 Course Home](../README.md) · [Day 25 ➡️](../Day-25-Regular-Expressions/README.md)
