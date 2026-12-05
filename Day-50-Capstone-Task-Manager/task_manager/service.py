"""
service.py - the "business logic": what the app can DO with tasks.
===================================================================

Course links:
    Day 14-17 - functions, keyword-only arguments, sorting with key=
    Day 31-37 - classes, dataclasses, enums
    Day 26    - collections.Counter for statistics
    Day 39    - type hints, Callable

Where this file sits
--------------------
    cli.py  (talks to the user)
       |
       v
    service.py  (rules: "completing a task records the time", sorting, stats)
       |
       v
    storage.py  (talks to SQLite)

The service never prints and never reads the keyboard. It takes plain Python
values and returns Task objects. That makes it easy to test, and lets a
different front end (a web app, a GUI, a chat bot) reuse it unchanged.

The clock is injected
---------------------
Code that calls datetime.now() directly is hard to test: the answer changes
every second. TaskService receives a `clock` function instead. Real use passes
datetime.now; tests pass `lambda: datetime(2026, 12, 2, 9, 0)` and get the
same "now" every run. This is called DEPENDENCY INJECTION.
"""

from __future__ import annotations

import logging
from collections import Counter
from collections.abc import Callable, Iterable
from dataclasses import dataclass, replace
from datetime import date, datetime
from enum import Enum

from .exceptions import ValidationError
from .models import Priority, Status, Task, clean_tags, parse_due
from .storage import TaskRepository

logger = logging.getLogger(__name__)

# A type alias (Day 39): "a function that takes no arguments and returns a datetime".
Clock = Callable[[], datetime]


class _Unset(Enum):
    """A unique "nothing was passed" marker for edit_task().

    Why not just use None? Because for `due`, None is a REAL value meaning
    "remove the due date". We need a third state meaning "leave it alone".
    PRO TIP: a one-member Enum is the type-checker-friendly way to make a
    sentinel - mypy understands `due: date | None | _Unset`.
    """

    TOKEN = 0


UNSET = _Unset.TOKEN


# =============================================================================
# Sorting - each option maps to a "key function" for sorted() (Day 17)
# =============================================================================
def _smart_key(task: Task, today: date) -> tuple:
    """Open before done, overdue first, then high priority, then soonest due.

    Python compares tuples item by item, left to right - so the FIRST item
    matters most and later items only break ties. False sorts before True.
    """
    return (
        task.is_done,                     # open tasks (False) first
        not task.is_overdue(today),       # overdue tasks (False here) first
        -task.priority.value,             # minus sign: HIGH (3) before LOW (1)
        task.due or date.max,             # no due date -> sorts last
        task.id or 0,                     # final tie-breaker: oldest first
    )


SORT_KEYS: dict[str, Callable[[Task, date], tuple]] = {
    "smart": _smart_key,
    "due": lambda t, today: (t.due or date.max, -t.priority.value, t.id or 0),
    "priority": lambda t, today: (-t.priority.value, t.due or date.max, t.id or 0),
    "created": lambda t, today: (t.created_at or datetime.min, t.id or 0),
    "title": lambda t, today: (t.title.casefold(), t.id or 0),
}
# PRO TIP: casefold() is a stronger lower() for case-insensitive comparison
# of international text (e.g. German "ss" vs "sharp s").


@dataclass(frozen=True)
class Stats:
    """A summary of the task list, returned by TaskService.stats()."""

    total: int
    pending: int
    done: int
    overdue: int
    due_today: int
    pending_by_priority: dict[str, int]

    @property
    def completion_rate(self) -> float:
        """Fraction of tasks done, from 0.0 to 1.0 (0.0 for an empty list)."""
        # Guard against dividing by zero when there are no tasks at all.
        return self.done / self.total if self.total else 0.0


class TaskService:
    """All the operations the app supports, independent of any user interface."""

    def __init__(self, repository: TaskRepository, clock: Clock = datetime.now) -> None:
        # NOTE: we pass the FUNCTION datetime.now (no brackets), not the
        # result datetime.now(). The service calls it whenever it needs the
        # current time. (Writing clock=datetime.now() would freeze the time at
        # the moment Python read this line - the classic default-argument
        # trap from Day 15.)
        self._repo = repository
        self._clock = clock

    # -------------------------------------------------------------------------
    # Time helpers
    # -------------------------------------------------------------------------
    def now(self) -> datetime:
        """Current time without microseconds (tidier when stored and shown)."""
        return self._clock().replace(microsecond=0)

    @property
    def today(self) -> date:
        return self._clock().date()

    # -------------------------------------------------------------------------
    # Input conversion - accept friendly values from any front end
    # -------------------------------------------------------------------------
    def _to_due(self, due: date | str | None) -> date | None:
        if due is None or isinstance(due, date):
            return due
        return parse_due(due, self.today)

    # -------------------------------------------------------------------------
    # Create
    # -------------------------------------------------------------------------
    def add_task(
        self,
        title: str,
        *,
        priority: Priority | str = Priority.MEDIUM,
        due: date | str | None = None,
        tags: Iterable[str] = (),
    ) -> Task:
        """Create and save a new task. Raises ValidationError for bad input."""
        task = Task(
            title=title,
            priority=Priority.parse(priority),
            due=self._to_due(due),
            # clean_tags (not tuple()!) so a lone string "work" stays one tag.
            tags=clean_tags(tags),
            created_at=self.now(),
        )
        saved = self._repo.add(task)
        logger.info("Added task #%s %r", saved.id, saved.title)
        return saved

    # -------------------------------------------------------------------------
    # Read
    # -------------------------------------------------------------------------
    def get_task(self, task_id: int) -> Task:
        return self._repo.get(task_id)

    def list_tasks(
        self,
        *,
        status: Status | None = Status.TODO,
        priority: Priority | str | None = None,
        tag: str | None = None,
        text: str | None = None,
        overdue_only: bool = False,
        due_within: int | None = None,
        sort: str = "smart",
    ) -> list[Task]:
        """Return tasks matching the filters, sorted.

        status=None means "open AND done". By default only open tasks show,
        which is what you want 90% of the time.
        """
        if sort not in SORT_KEYS:
            raise ValidationError(f"Unknown sort {sort!r}. Choose from: {', '.join(SORT_KEYS)}")
        if due_within is not None and due_within < 0:
            raise ValidationError("--due-within must be 0 or more days")

        # Normalise the tag the same way tags are saved ("Work" -> "work").
        clean_tag = clean_tags([tag])[0] if tag else None
        tasks = self._repo.find(
            status=status,
            priority=Priority.parse(priority) if priority is not None else None,
            tag=clean_tag,
            text=text,
        )

        today = self.today
        # Date-based filters are done in Python, because "overdue" depends on
        # today's date, which the service (not the database) is in charge of.
        if overdue_only:
            tasks = [t for t in tasks if t.is_overdue(today)]
        if due_within is not None:
            tasks = [
                t for t in tasks
                if not t.is_done and t.due is not None and t.days_until_due(today) <= due_within
            ]

        key_function = SORT_KEYS[sort]
        # sorted() calls the key function once per task and orders by the result.
        return sorted(tasks, key=lambda task: key_function(task, today))

    def search(self, text: str) -> list[Task]:
        """Find open AND done tasks whose title or tags contain `text`."""
        cleaned = text.strip()
        if not cleaned:
            raise ValidationError("Search text cannot be empty")
        return self.list_tasks(status=None, text=cleaned)

    def stats(self) -> Stats:
        """Count tasks by state and priority."""
        tasks = self._repo.find()
        today = self.today
        pending = [t for t in tasks if not t.is_done]
        # Counter (Day 26) counts how many times each value appears.
        by_priority = Counter(t.priority.label for t in pending)
        return Stats(
            total=len(tasks),
            pending=len(pending),
            done=len(tasks) - len(pending),
            overdue=sum(1 for t in pending if t.is_overdue(today)),
            due_today=sum(1 for t in pending if t.due == today),
            # Always include all three priorities, highest first, even if 0.
            pending_by_priority={p.label: by_priority[p.label] for p in reversed(Priority)},
        )

    # -------------------------------------------------------------------------
    # Update
    # -------------------------------------------------------------------------
    def complete_task(self, task_id: int) -> tuple[Task, bool]:
        """Mark a task done. Returns (task, changed).

        Completing an already-done task is NOT an error - it just reports
        changed=False. Operations that are safe to repeat are called
        "idempotent", and they make scripts much more forgiving.
        """
        task = self._repo.get(task_id)
        if task.is_done:
            return task, False
        updated = replace(task, status=Status.DONE, completed_at=self.now())
        return self._repo.update(updated), True

    def reopen_task(self, task_id: int) -> tuple[Task, bool]:
        """Mark a done task as open again. Returns (task, changed)."""
        task = self._repo.get(task_id)
        if not task.is_done:
            return task, False
        updated = replace(task, status=Status.TODO, completed_at=None)
        return self._repo.update(updated), True

    def edit_task(
        self,
        task_id: int,
        *,
        title: str | None = None,
        priority: Priority | str | None = None,
        due: date | str | None | _Unset = UNSET,
        tags: Iterable[str] | None = None,
    ) -> Task:
        """Change some fields of a task. Only the arguments you pass change.

        Pass due=None to REMOVE the due date, and tags=[] to remove all tags.
        """
        task = self._repo.get(task_id)

        # Collect only the fields that should change into a dict...
        changes: dict[str, object] = {}
        if title is not None:
            changes["title"] = title
        if priority is not None:
            changes["priority"] = Priority.parse(priority)
        if due is not UNSET:  # compare sentinels with `is`
            changes["due"] = self._to_due(due)  # type: ignore[arg-type]
        if tags is not None:
            changes["tags"] = clean_tags(tags)

        if not changes:
            raise ValidationError(
                "Nothing to change - pass at least one option such as --title or --priority"
            )
        # ...then unpack it into replace() with ** (Day 15). replace() builds a
        # new Task, so __post_init__ validates the new values automatically.
        updated = replace(task, **changes)
        return self._repo.update(updated)

    # -------------------------------------------------------------------------
    # Delete
    # -------------------------------------------------------------------------
    def delete_task(self, task_id: int) -> Task:
        """Delete a task and return it (so the caller can say what was deleted)."""
        task = self._repo.get(task_id)
        self._repo.delete(task_id)
        return task

    def clear_completed(self) -> int:
        """Delete all done tasks. Returns how many were removed."""
        return self._repo.delete_completed()
