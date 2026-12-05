"""
models.py - the data the app works with: Task, Priority and Status.
===================================================================

Course links:
    Day 37 - dataclasses and enums (the heart of this file)
    Day 24 - dates and timedelta (due dates)
    Day 25 - regular expressions (validating tags and "+3" style dates)
    Day 22 - raising our own ValidationError
    Day 39 - type hints everywhere

Design idea: "make invalid states impossible"
---------------------------------------------
A Task checks its own data the moment it is created (in __post_init__).
If you hold a Task object, you KNOW its title isn't empty and its tags are
clean - no other part of the program has to re-check. Validation lives in
ONE place instead of being sprinkled everywhere.

This file has no idea that SQLite or the command line exist. Keeping the
"domain model" free of storage and user-interface code means we could swap
SQLite for JSON, or the CLI for a web page, without touching it.
"""

from __future__ import annotations  # lets us write `date | None` hints on 3.10 everywhere

import re
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from enum import Enum

from .exceptions import ValidationError

# -----------------------------------------------------------------------------
# Constants - UPPER_CASE names signal "don't change me" (PEP 8, Day 43).
# -----------------------------------------------------------------------------
MAX_TITLE_LENGTH = 200

# A tag starts with a letter or digit, then up to 29 more letters, digits,
# "_" or "-".  Examples: "work", "q4-goals", "home_improvement".
TAG_PATTERN = re.compile(r"^[a-z0-9][a-z0-9_-]{0,29}$")

# "+3" or "+3d" means "3 days from today". (\d{1,4}) captures the number.
RELATIVE_DAYS_PATTERN = re.compile(r"^\+(\d{1,4})d?$")

WEEKDAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")


# =============================================================================
# ENUMS - a fixed set of named choices (Day 37)
# =============================================================================
class Priority(Enum):
    """How important a task is. The numbers make sorting easy (HIGH > LOW)."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3

    # GOTCHA: inside an Enum body, every plain `NAME = value` line becomes a
    # MEMBER. That's why the alias table used by parse() lives OUTSIDE the
    # class (see _PRIORITY_ALIASES below). Methods and properties are fine.

    @property
    def label(self) -> str:
        """Human-friendly lowercase name: Priority.HIGH.label -> 'high'."""
        return self.name.lower()

    @classmethod
    def parse(cls, value: str | int | Priority) -> Priority:
        """Turn user input like 'high', 'H' or 3 into a Priority.

        >>> Priority.parse("h")
        <Priority.HIGH: 3>
        """
        if isinstance(value, Priority):  # already a Priority - nothing to do
            return value
        key = str(value).strip().lower()
        try:
            return _PRIORITY_ALIASES[key]
        except KeyError:
            # `from None` hides the internal KeyError from the traceback,
            # because it's an implementation detail (Day 22, exception chaining).
            raise ValidationError(
                f"Unknown priority {value!r}. Use low, medium or high."
            ) from None


# Every spelling we accept for each priority. Built AFTER the class exists.
_PRIORITY_ALIASES = {
    "l": Priority.LOW, "low": Priority.LOW, "1": Priority.LOW,
    "m": Priority.MEDIUM, "med": Priority.MEDIUM, "medium": Priority.MEDIUM,
    "normal": Priority.MEDIUM, "2": Priority.MEDIUM,
    "h": Priority.HIGH, "high": Priority.HIGH, "3": Priority.HIGH,
    "urgent": Priority.HIGH,
}


class Status(Enum):
    """Whether a task still needs doing. The values are what we store in SQLite."""

    TODO = "todo"
    DONE = "done"

    # PRO TIP: Python 3.11 added enum.StrEnum, but this course supports 3.10,
    # so we use a plain Enum and read `.value` explicitly when we need text.


# =============================================================================
# VALIDATION HELPERS - small, pure functions that are easy to test
# =============================================================================
def clean_title(title: object) -> str:
    """Return the title with extra whitespace removed, or raise ValidationError.

    >>> clean_title("  Buy   milk ")
    'Buy milk'
    """
    if not isinstance(title, str):
        raise ValidationError(f"Title must be text, got {type(title).__name__}")
    # str.split() with no argument splits on ANY run of whitespace (spaces,
    # tabs, newlines) and drops empty pieces. Joining with " " therefore
    # collapses "  Buy \n milk  " into "Buy milk" (Day 4).
    cleaned = " ".join(title.split())
    if not cleaned:
        raise ValidationError("Title cannot be empty")
    if len(cleaned) > MAX_TITLE_LENGTH:
        raise ValidationError(
            f"Title is too long ({len(cleaned)} characters, max {MAX_TITLE_LENGTH})"
        )
    return cleaned


def clean_tags(tags: Iterable[str] | str) -> tuple[str, ...]:
    """Normalise tags: lowercase, split on commas, validate, remove duplicates.

    >>> clean_tags(["Work", "home,work", " urgent "])
    ('work', 'home', 'urgent')
    """
    # GOTCHA: a plain string is ALSO iterable - looping over "work" gives
    # "w", "o", "r", "k". Wrap a lone string in a list so we treat it as ONE tag.
    if isinstance(tags, str):
        tags = [tags]

    result: list[str] = []
    for raw in tags:
        # Each item may itself hold several comma-separated tags: "a,b".
        for piece in str(raw).split(","):
            tag = piece.strip().lower()
            if not tag:
                continue  # ignore empty pieces like the gap in "a,,b"
            if not TAG_PATTERN.match(tag):
                raise ValidationError(
                    f"Invalid tag {tag!r}: use 1-30 letters, digits, '-' or '_'"
                )
            if tag not in result:  # keep the FIRST occurrence, preserve order
                result.append(tag)
    # A tuple (Day 10) is immutable - perfect for a frozen dataclass field.
    return tuple(result)


def parse_due(text: str, today: date) -> date:
    """Understand friendly due dates relative to `today`.

    Accepted forms:
        2026-12-24     an ISO date (YYYY-MM-DD)
        today          today
        tomorrow       today + 1 day
        +3  or  +3d    3 days from today
        friday / fri   the NEXT Friday (1-7 days ahead, never today)

    `today` is passed in instead of calling date.today() inside, so tests can
    use a fixed date and always get the same answer (dependency injection).
    """
    cleaned = text.strip().lower()

    # The match statement (Day 6) reads nicely for "which special word is it?"
    match cleaned:
        case "today":
            return today
        case "tomorrow":
            return today + timedelta(days=1)

    # The walrus operator := assigns AND tests in one step (Python 3.8+).
    if relative := RELATIVE_DAYS_PATTERN.match(cleaned):
        return today + timedelta(days=int(relative.group(1)))

    # Weekday names: accept the full name or any prefix of 3+ letters ("fri").
    if len(cleaned) >= 3:
        for index, name in enumerate(WEEKDAYS):
            if name.startswith(cleaned):
                # date.weekday(): Monday == 0 ... Sunday == 6.
                # The modulo (%) wraps around the week; "or 7" turns "today"
                # (0 days ahead) into "same day next week".
                days_ahead = (index - today.weekday()) % 7 or 7
                return today + timedelta(days=days_ahead)

    try:
        return date.fromisoformat(cleaned)
    except ValueError:
        raise ValidationError(
            f"Invalid due date {text!r}. Use YYYY-MM-DD, today, tomorrow, "
            "+N (days from now) or a weekday name."
        ) from None


# =============================================================================
# THE TASK DATACLASS (Day 37)
# =============================================================================
@dataclass(frozen=True)
class Task:
    """One thing to do.

    frozen=True makes Task IMMUTABLE: after creation, `task.title = "x"`
    raises an error. To "change" a task we build a modified copy with
    dataclasses.replace(task, title="x"). Immutable objects can't be changed
    by surprise from some other part of the program - a big source of bugs.
    """

    # GOTCHA: fields WITHOUT a default must come before fields WITH one,
    # otherwise the dataclass decorator raises a TypeError.
    title: str
    priority: Priority = Priority.MEDIUM
    due: date | None = None
    tags: tuple[str, ...] = ()
    status: Status = Status.TODO
    id: int | None = None                   # None until the database assigns one
    created_at: datetime | None = None
    completed_at: datetime | None = None

    def __post_init__(self) -> None:
        """Validate and normalise every field right after __init__ runs."""
        # PRO TIP: a frozen dataclass blocks normal assignment - even here!
        # object.__setattr__ bypasses the block. This is the standard, documented
        # way to normalise fields in a frozen dataclass's __post_init__.
        object.__setattr__(self, "title", clean_title(self.title))
        object.__setattr__(self, "tags", clean_tags(self.tags))

        if not isinstance(self.priority, Priority):
            raise ValidationError(f"priority must be a Priority, got {self.priority!r}")
        if not isinstance(self.status, Status):
            raise ValidationError(f"status must be a Status, got {self.status!r}")
        # GOTCHA: datetime is a SUBCLASS of date, so isinstance(now, date) is
        # True. We want a pure calendar date for `due`, so reject datetimes.
        if self.due is not None and (
            not isinstance(self.due, date) or isinstance(self.due, datetime)
        ):
            raise ValidationError(f"due must be a date (not a datetime), got {self.due!r}")
        if self.status is Status.TODO and self.completed_at is not None:
            raise ValidationError("an open task can't have a completed_at time")

    # --- Convenience properties and methods ---------------------------------
    @property
    def is_done(self) -> bool:
        """True when the task has been completed."""
        return self.status is Status.DONE  # `is` is right for enum members

    def days_until_due(self, today: date) -> int | None:
        """Days from `today` to the due date (negative = late). None if no due date."""
        if self.due is None:
            return None
        # Subtracting two dates gives a timedelta; .days is a whole number.
        return (self.due - today).days

    def is_overdue(self, today: date) -> bool:
        """An open task whose due date is already in the past."""
        days = self.days_until_due(today)
        return not self.is_done and days is not None and days < 0
