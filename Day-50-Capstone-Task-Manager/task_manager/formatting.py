"""
formatting.py - turning Task objects into text for the terminal.
================================================================

Course links:
    Day 5  - f-strings and format specifiers (:>3, :<10, :.0%)
    Day 13 - comprehensions
    Day 8  - zip() and enumerate()

Why a separate file?
--------------------
Every function here takes data and RETURNS a string - none of them print.
"Pure" functions like these are trivial to test: call it, compare the string.
The CLI decides where the text goes (screen, file, test buffer).

Output is plain ASCII on purpose ("[x]" instead of a tick symbol), so it
works in every terminal, including older Windows consoles.
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import date, datetime

from .models import Task
from .service import Stats

TITLE_WIDTH = 40  # longer titles are shortened in tables (full title in `show`)


def shorten(text: str, width: int) -> str:
    """Cut text to `width` characters, ending with '...' if it was too long.

    >>> shorten("Read the whole Python documentation", 20)
    'Read the whole Py...'
    """
    if len(text) <= width:
        return text
    return text[: width - 3] + "..."


def describe_due(task: Task, today: date) -> str:
    """'2026-12-04 (in 2d)', '2026-11-30 (2d late)', '-' when there's no due date."""
    if task.due is None:
        return "-"
    iso = task.due.isoformat()
    if task.is_done:
        return iso  # "late" or "in 2 days" no longer matters for done tasks
    days = task.days_until_due(today)
    if days is None:  # can't happen (due is set), but keeps type checkers happy
        return iso
    if days < 0:
        return f"{iso} ({-days}d late)"
    if days == 0:
        return f"{iso} (today)"
    if days == 1:
        return f"{iso} (tomorrow)"
    return f"{iso} (in {days}d)"


def format_table(tasks: Sequence[Task], today: date) -> str:
    """Render tasks as an aligned text table.

        ID  Done  Priority  Due                 Title           Tags
        --  ----  --------  ------------------  --------------  ----
         1  [ ]   high      2026-12-02 (today)  Write report    work
    """
    if not tasks:
        return "No tasks found."

    headers = ("ID", "Done", "Priority", "Due", "Title", "Tags")
    # Build every cell as a string first, so we can measure the widths.
    rows = [
        (
            str(task.id),
            "[x]" if task.is_done else "[ ]",
            task.priority.label,
            describe_due(task, today),
            shorten(task.title, TITLE_WIDTH),
            ",".join(task.tags) or "-",
        )
        for task in tasks
    ]

    # Each column is as wide as its longest cell (or its header).
    # zip(*rows) "transposes" the table: it groups the 1st cells of every row,
    # then the 2nd cells, and so on - i.e. it gives us the COLUMNS.
    widths = [
        max(len(header), *(len(cell) for cell in column))
        for header, column in zip(headers, zip(*rows))
    ]

    def render(cells: Sequence[str]) -> str:
        # The ID column is right-aligned (numbers line up), the rest left.
        # f"{text:>{width}}" pads on the left; :<  pads on the right.
        parts = [
            f"{cell:>{width}}" if index == 0 else f"{cell:<{width}}"
            for index, (cell, width) in enumerate(zip(cells, widths))
        ]
        # rstrip() removes trailing spaces after the last column.
        return "  ".join(parts).rstrip()

    lines = [render(headers), render(["-" * w for w in widths])]
    lines.extend(render(row) for row in rows)
    return "\n".join(lines)


def format_details(task: Task, today: date) -> str:
    """A multi-line description of one task (used by the `show` command)."""

    def stamp(moment: datetime | None) -> str:
        # strftime formats a datetime: 2026-12-02 09:00 (Day 24).
        return moment.strftime("%Y-%m-%d %H:%M") if moment else "-"

    rows = [
        ("Status", task.status.value),
        ("Priority", task.priority.label),
        ("Due", describe_due(task, today)),
        ("Tags", ", ".join(task.tags) or "-"),
        ("Created", stamp(task.created_at)),
        ("Completed", stamp(task.completed_at)),
    ]
    lines = [f"Task #{task.id}: {task.title}"]
    # f"{label + ':':<11}" pads every label to the same width so values line up.
    lines.extend(f"  {label + ':':<11}{value}" for label, value in rows)
    return "\n".join(lines)


def progress_bar(fraction: float, width: int = 20) -> str:
    """An ASCII progress bar: progress_bar(0.5, 10) -> '[#####.....]  50%'"""
    fraction = min(max(fraction, 0.0), 1.0)  # clamp into the range 0..1
    filled = round(fraction * width)
    # :>4.0% formats 0.5 as ' 50%' (multiply by 100, add %, right-align in 4).
    return f"[{'#' * filled}{'.' * (width - filled)}] {fraction:>4.0%}"


def format_stats(stats: Stats) -> str:
    """Summarise a Stats object in a few lines."""
    by_priority = " | ".join(f"{label} {count}" for label, count in stats.pending_by_priority.items())
    return "\n".join(
        [
            f"Tasks:      {stats.total} total, {stats.pending} open, {stats.done} done",
            f"Progress:   {progress_bar(stats.completion_rate)}",
            f"Attention:  {stats.overdue} overdue, {stats.due_today} due today",
            f"Open by priority: {by_priority}",
        ]
    )


def plural(count: int, word: str, plural_word: str | None = None) -> str:
    """plural(1, 'task') -> '1 task'   plural(3, 'task') -> '3 tasks'

    Irregular words pass their plural: plural(2, 'match', 'matches').
    """
    if count == 1:
        return f"{count} {word}"
    return f"{count} {plural_word or word + 's'}"
