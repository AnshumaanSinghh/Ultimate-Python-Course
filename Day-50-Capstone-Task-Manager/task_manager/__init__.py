"""
task_manager - the Day 50 capstone package.
===========================================

A folder containing an __init__.py file is a PACKAGE (Day 19). This file runs
the first time anything does `import task_manager`, and whatever it defines
becomes available as `task_manager.<name>`.

We use it to:
1. Store the version number in one place (cli.py prints it for --version).
2. Re-export the most useful classes, so users can write
       from task_manager import TaskService, TaskRepository
   instead of remembering which module each class lives in.

Package map (each module only imports from the ones BELOW it - no cycles):

    cli.py          command line: argparse, printing, exit codes
    formatting.py   Task objects -> text tables
    service.py      business rules: add, complete, sort, stats
    storage.py      SQLite repository
    models.py       Task, Priority, Status, validation
    exceptions.py   the error family
"""

__version__ = "1.0.0"

from .exceptions import StorageError, TaskManagerError, TaskNotFoundError, ValidationError
from .models import Priority, Status, Task
from .service import Stats, TaskService
from .storage import TaskRepository

# __all__ lists the public names. `from task_manager import *` imports exactly
# these, and tools/readers treat them as the official API.
__all__ = [
    "Priority",
    "Stats",
    "Status",
    "StorageError",
    "Task",
    "TaskManagerError",
    "TaskNotFoundError",
    "TaskRepository",
    "TaskService",
    "ValidationError",
    "__version__",
]
