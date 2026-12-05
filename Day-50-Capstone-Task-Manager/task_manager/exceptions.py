"""
exceptions.py - every error our app raises on purpose.
=========================================================

Course link: Day 22 (Exceptions) - custom exception hierarchies.

Why create our own exception classes?
-------------------------------------
Built-in errors like ValueError or KeyError say *what kind* of thing went
wrong, but not *where it came from*. By giving the app its own family of
errors we get three benefits:

1. Callers can catch `TaskManagerError` to handle ANY problem from our app,
   while real bugs (TypeError, AttributeError...) still crash loudly.
2. Each error carries extra information (like the missing task id).
3. Each error knows which exit code the command-line tool should return.

The family tree looks like this:

    Exception
     +-- TaskManagerError            exit code 1 (base class)
          +-- ValidationError        exit code 2 (bad input from the user)
          +-- TaskNotFoundError      exit code 3 (no task with that id)
          +-- StorageError           exit code 4 (database problem)

PRO TIP: Exit codes matter for scripting. A shell script can do
    python main.py done 7 || echo "something went wrong"
because any non-zero exit code means "failure". Using a *different* code for
each failure type lets scripts react differently to each one.
"""

from __future__ import annotations


class TaskManagerError(Exception):
    """Base class for every error this app raises on purpose."""

    # A CLASS attribute (Day 32): shared by every instance, and subclasses
    # override it with their own value. The CLI reads it to pick an exit code.
    exit_code: int = 1


class ValidationError(TaskManagerError, ValueError):
    """The user gave us input we can't accept (empty title, bad date...)."""

    exit_code = 2

    # PRO TIP: inheriting from BOTH TaskManagerError and ValueError (multiple
    # inheritance, Day 33) means code that already does `except ValueError:`
    # keeps working, while our own code can catch TaskManagerError.


class TaskNotFoundError(TaskManagerError, LookupError):
    """No task exists with the requested id."""

    exit_code = 3

    def __init__(self, task_id: int) -> None:
        # super().__init__ stores the message, so str(error) returns it.
        super().__init__(f"Task #{task_id} not found")
        # Keep the id as data too - code that catches the error can use it
        # without having to parse the message text.
        self.task_id = task_id


class StorageError(TaskManagerError):
    """Something went wrong while reading or writing the database."""

    exit_code = 4
