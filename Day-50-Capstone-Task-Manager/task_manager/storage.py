"""
storage.py - saving and loading tasks with SQLite.
===================================================

Course links:
    Day 47 - sqlite3, parameterised queries, transactions
    Day 29 - context managers (`with repo:` and the _transaction helper)
    Day 21 - pathlib for the database file location
    Day 42 - logging what the database layer does

The "repository" pattern
------------------------
TaskRepository is the ONLY code in the app that knows SQL exists. Everyone
else asks it for Task objects ("give me task 3", "save this task") and gets
Task objects back. Benefits:

* The rest of the app is simpler - no SQL strings scattered around.
* Tests can use a fast in-memory database (":memory:").
* Swapping SQLite for something else later means rewriting ONE file.

How a task is stored
--------------------
    Python Task field        SQLite column     example stored value
    -----------------        -------------     --------------------
    id                       id                3
    title                    title             'Write report'
    priority (Priority)      priority          3            (Priority.HIGH.value)
    due (date | None)        due               '2026-12-24' or NULL
    tags (tuple)             tags              ',work,urgent,'   (see below)
    status (Status)          status            'todo'
    created_at (datetime)    created_at        '2026-12-02T09:00:00'
    completed_at             completed_at      NULL or an ISO timestamp

PRO TIP: we convert dates to ISO strings ourselves. sqlite3's automatic date
"adapters" are deprecated since Python 3.12, and explicit conversion keeps
the stored format obvious and portable.
"""

from __future__ import annotations

import logging
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import replace
from datetime import date, datetime
from pathlib import Path
from types import TracebackType

from .exceptions import StorageError, TaskNotFoundError
from .models import Priority, Status, Task

# One logger per module, named after the module ("task_manager.storage").
# Library code only CREATES loggers; the application (cli.py) decides where
# log messages go and which levels are shown (Day 42).
logger = logging.getLogger(__name__)

# Bump this number whenever the table layout changes, and add a migration step
# in _migrate(). SQLite stores it for us in the built-in "user_version" field.
SCHEMA_VERSION = 1

SCHEMA_V1 = """
CREATE TABLE IF NOT EXISTS tasks (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    title        TEXT    NOT NULL CHECK (length(title) > 0),
    priority     INTEGER NOT NULL CHECK (priority BETWEEN 1 AND 3),
    due          TEXT,
    tags         TEXT    NOT NULL DEFAULT '',
    status       TEXT    NOT NULL CHECK (status IN ('todo', 'done')),
    created_at   TEXT    NOT NULL,
    completed_at TEXT
);
-- An index makes "open tasks ordered by due date" fast even with many rows.
CREATE INDEX IF NOT EXISTS idx_tasks_status_due ON tasks (status, due);
"""
# PRO TIP: the CHECK constraints are a second line of defence. models.py
# already validates, but the database itself now refuses bad rows even if
# someone edits it with another tool.


class TaskRepository:
    """Stores Task objects in an SQLite database file (or in memory).

    Use it as a context manager so the connection is always closed:

        with TaskRepository("tasks.db") as repo:
            task = repo.add(Task("Buy milk", created_at=datetime.now()))
    """

    def __init__(self, path: str | Path = ":memory:") -> None:
        # ":memory:" is a special name: a brand-new database that lives only
        # in RAM and disappears when closed. Perfect for tests and demos.
        self.path = str(path)
        try:
            if self.path != ":memory:":
                # Create the folder (e.g. ~/.task_manager) if it doesn't exist.
                Path(self.path).expanduser().parent.mkdir(parents=True, exist_ok=True)
                self.path = str(Path(self.path).expanduser())
            self._conn = sqlite3.connect(self.path)
        except (OSError, sqlite3.Error) as error:
            # `from error` keeps the original cause in the traceback (chaining).
            raise StorageError(f"Can't open database {self.path!r}: {error}") from error

        # Row factory: rows behave like dicts, so we can write row["title"]
        # instead of remembering that title is column number 1.
        self._conn.row_factory = sqlite3.Row
        try:
            self._migrate()
        except StorageError:
            self._conn.close()  # don't leave the file locked if setup fails
            raise               # a bare `raise` re-raises the same exception
        logger.debug("Opened database %s", self.path)

    # -------------------------------------------------------------------------
    # Context manager support (Day 29): `with TaskRepository(...) as repo:`
    # -------------------------------------------------------------------------
    def __enter__(self) -> TaskRepository:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        self.close()
        # Returning None (falsy) means "don't swallow exceptions".

    def close(self) -> None:
        """Close the database connection. Safe to call more than once."""
        # GOTCHA: `with sqlite3.connect(...) as conn:` only COMMITS or ROLLS
        # BACK - it does NOT close the connection. On Windows an open
        # connection keeps the file locked, so we always close explicitly.
        self._conn.close()

    # -------------------------------------------------------------------------
    # Internal helpers
    # -------------------------------------------------------------------------
    @contextmanager
    def _transaction(self) -> Iterator[sqlite3.Connection]:
        """Run a block of SQL as ONE all-or-nothing transaction.

        Using the connection as a context manager commits if the block
        succeeds and rolls back if it raises. We also translate low-level
        sqlite3 errors into our own StorageError, so callers only need to
        know about our exception types.
        """
        try:
            with self._conn:
                yield self._conn
        except sqlite3.Error as error:
            raise StorageError(f"Database error: {error}") from error

    def _migrate(self) -> None:
        """Create or upgrade the tables so they match SCHEMA_VERSION."""
        try:
            (version,) = self._conn.execute("PRAGMA user_version").fetchone()
            if version < 1:
                # executescript runs several statements at once (it commits first).
                self._conn.executescript(SCHEMA_V1)
                # PRAGMA statements can't use "?" placeholders, but SCHEMA_VERSION
                # is our own integer constant - never user input - so this is safe.
                self._conn.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
                self._conn.commit()
                logger.debug("Created schema version %d", SCHEMA_VERSION)
            # Future upgrades go here, e.g.:
            # if version < 2:
            #     self._conn.execute("ALTER TABLE tasks ADD COLUMN notes TEXT")
        except sqlite3.Error as error:
            raise StorageError(f"Can't prepare database: {error}") from error

    @staticmethod
    def _to_params(task: Task) -> tuple[object, ...]:
        """Convert a Task into values for the SQL placeholders (in column order)."""
        if task.created_at is None:
            raise StorageError("A task must have created_at set before it is saved")
        return (
            task.title,
            task.priority.value,
            task.due.isoformat() if task.due else None,
            _encode_tags(task.tags),
            task.status.value,
            task.created_at.isoformat(),
            task.completed_at.isoformat() if task.completed_at else None,
        )

    @staticmethod
    def _from_row(row: sqlite3.Row) -> Task:
        """Convert one database row back into a Task object."""
        return Task(
            id=row["id"],
            title=row["title"],
            priority=Priority(row["priority"]),     # 3 -> Priority.HIGH
            due=date.fromisoformat(row["due"]) if row["due"] else None,
            tags=_decode_tags(row["tags"]),
            status=Status(row["status"]),           # 'todo' -> Status.TODO
            created_at=datetime.fromisoformat(row["created_at"]),
            completed_at=(
                datetime.fromisoformat(row["completed_at"]) if row["completed_at"] else None
            ),
        )

    # -------------------------------------------------------------------------
    # Public API - CRUD: Create, Read, Update, Delete
    # -------------------------------------------------------------------------
    def add(self, task: Task) -> Task:
        """Insert a new task and return a copy that has its new id."""
        with self._transaction() as conn:
            # ALWAYS use "?" placeholders for values. sqlite3 sends the values
            # separately from the SQL text, so a title like
            #     x'); DROP TABLE tasks; --
            # is stored as harmless text. Building SQL with f-strings and user
            # input is how SQL injection happens (Day 47).
            cursor = conn.execute(
                "INSERT INTO tasks (title, priority, due, tags, status, created_at, completed_at)"
                " VALUES (?, ?, ?, ?, ?, ?, ?)",
                self._to_params(task),
            )
        new_id = cursor.lastrowid
        logger.debug("Inserted task #%s", new_id)
        # The Task is frozen, so we return a modified COPY with the id filled in.
        return replace(task, id=new_id)

    def get(self, task_id: int) -> Task:
        """Return the task with this id, or raise TaskNotFoundError."""
        row = self._conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        # GOTCHA: (task_id,) with a trailing comma is a 1-item tuple.
        # (task_id) without it is just task_id in brackets!
        if row is None:
            raise TaskNotFoundError(task_id)
        return self._from_row(row)

    def find(
        self,
        *,
        status: Status | None = None,
        priority: Priority | None = None,
        tag: str | None = None,
        text: str | None = None,
    ) -> list[Task]:
        """Return tasks matching ALL the given filters (None = don't filter).

        The `*` makes every argument keyword-only (Day 15), so calls read
        clearly: repo.find(status=Status.TODO, tag="work").
        """
        clauses: list[str] = []
        params: list[object] = []
        if status is not None:
            clauses.append("status = ?")
            params.append(status.value)
        if priority is not None:
            clauses.append("priority = ?")
            params.append(priority.value)
        if tag is not None:
            # Tags are stored as ",work,urgent," so searching for ",work,"
            # can't accidentally match a tag like "homework".
            clauses.append("tags LIKE ? ESCAPE '\\'")
            params.append(f"%,{_escape_like(tag)},%")
        if text is not None:
            clauses.append("(title LIKE ? ESCAPE '\\' OR tags LIKE ? ESCAPE '\\')")
            pattern = f"%{_escape_like(text)}%"
            params.extend([pattern, pattern])

        # PRO TIP: we DO build this SQL string dynamically, but only from our
        # own fixed fragments above. Every user-supplied VALUE still travels
        # through a "?" placeholder, so this stays injection-proof.
        sql = "SELECT * FROM tasks"
        if clauses:
            sql += " WHERE " + " AND ".join(clauses)
        sql += " ORDER BY id"

        rows = self._conn.execute(sql, params).fetchall()
        return [self._from_row(row) for row in rows]

    def update(self, task: Task) -> Task:
        """Save changes to an existing task. Raises TaskNotFoundError if it's gone."""
        if task.id is None:
            raise StorageError("Can't update a task that has no id - add it first")
        with self._transaction() as conn:
            cursor = conn.execute(
                "UPDATE tasks SET title = ?, priority = ?, due = ?, tags = ?,"
                " status = ?, created_at = ?, completed_at = ? WHERE id = ?",
                (*self._to_params(task), task.id),
            )
        # rowcount tells us how many rows the UPDATE touched - 0 means no such id.
        if cursor.rowcount == 0:
            raise TaskNotFoundError(task.id)
        logger.debug("Updated task #%s", task.id)
        return task

    def delete(self, task_id: int) -> None:
        """Delete one task. Raises TaskNotFoundError if it doesn't exist."""
        with self._transaction() as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cursor.rowcount == 0:
            raise TaskNotFoundError(task_id)
        logger.debug("Deleted task #%s", task_id)

    def delete_completed(self) -> int:
        """Delete every finished task and return how many were removed."""
        with self._transaction() as conn:
            cursor = conn.execute("DELETE FROM tasks WHERE status = ?", (Status.DONE.value,))
        logger.debug("Deleted %d completed task(s)", cursor.rowcount)
        return cursor.rowcount


# =============================================================================
# Module-level helpers (the leading underscore means "internal use only")
# =============================================================================
def _encode_tags(tags: tuple[str, ...]) -> str:
    """('work', 'home') -> ',work,home,'   and   () -> ''"""
    return f",{','.join(tags)}," if tags else ""


def _decode_tags(stored: str) -> tuple[str, ...]:
    """',work,home,' -> ('work', 'home')"""
    return tuple(tag for tag in stored.split(",") if tag)


def _escape_like(text: str) -> str:
    r"""Escape LIKE wildcards so user text is matched literally.

    In SQL LIKE patterns, % means "any characters" and _ means "any ONE
    character". Searching for "100%" must not match everything, so we put a
    backslash before %, _ and the backslash itself (the query declares
    ESCAPE '\').
    """
    return text.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
