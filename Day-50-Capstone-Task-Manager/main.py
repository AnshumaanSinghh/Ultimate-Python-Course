"""
main.py - entry point for the Day 50 capstone: a command-line Task Manager.
===========================================================================

Usage
-----
    python main.py --demo                     a guided tour (uses a temporary database)
    python main.py add Buy milk -p high -d tomorrow -t shopping
    python main.py list
    python main.py done 1
    python main.py --help                     every command and option

Your tasks are saved in ~/.task_manager/tasks.db (in your home folder, NOT in
this repo). Use --db PATH or the TASK_MANAGER_DB environment variable to keep
them somewhere else, e.g. a separate database while you experiment:

    python main.py --db practice.db add Try the edit command

How this file works
-------------------
All the real code lives in the task_manager/ package. This file only:
  1. runs the scripted demo when you pass --demo, or
  2. passes your command to task_manager.cli.main() and exits with its code.

A thin entry point like this is a common professional pattern: the package
stays importable and testable, and the script is just the "on switch".
"""

from __future__ import annotations

import shlex
import sys
import tempfile
from datetime import datetime
from pathlib import Path

from task_manager.cli import main

# The demo pretends it is always this moment, so its output is identical on
# every run and every computer (the same "fixed clock" idea the tests use).
DEMO_NOW = datetime(2026, 12, 2, 9, 0)  # a Wednesday morning

# Each step: (explanation, command words, expected exit code).
# Steps that SHOULD fail are included on purpose to show the error handling.
DEMO_STEPS: list[tuple[str, list[str], int]] = [
    ("Add a few tasks. Priority, due date and tags are optional.",
     ["add", "Write project report", "--priority", "high", "--due", "today", "--tag", "work"], 0),
    ("Due dates can be ISO dates - this one is already in the past.",
     ["add", "Pay electricity bill", "-p", "high", "-d", "2026-11-30", "-t", "home,bills"], 0),
    ("...or relative: +3 means three days from today.",
     ["add", "Read Fluent Python chapter 3", "-d", "+3", "-t", "reading", "-t", "learning"], 0),
    ("No quotes needed for multi-word titles.",
     ["add", "Water", "the", "plants", "-p", "low", "-t", "home"], 0),
    ("Weekday names work too (the NEXT Saturday).",
     ["add", "Plan weekend trip", "-p", "low", "-d", "saturday", "-t", "personal"], 0),
    ("List open tasks - smart sort puts overdue and urgent work first.",
     ["list"], 0),
    ("Complete a task (you can pass several ids at once).",
     ["done", "2"], 0),
    ("Change some fields of a task. Only the options you pass change.",
     ["edit", "4", "--due", "tomorrow", "--priority", "medium"], 0),
    ("Show everything, including completed tasks, ordered by due date.",
     ["list", "--all", "--sort", "due"], 0),
    ("Filter by tag.",
     ["list", "--tag", "home", "--all"], 0),
    ("Search titles and tags (case-insensitive).",
     ["search", "python"], 0),
    ("See every detail of one task.",
     ["show", "1"], 0),
    ("A quick summary of your progress.",
     ["stats"], 0),
    ("Errors are friendly and use meaningful exit codes. 3 = not found:",
     ["show", "99"], 3),
    ("2 = invalid input:",
     ["add", "Celebrate", "--due", "someday"], 2),
    ("Clean up: delete every completed task.",
     ["clear"], 0),
    ("What's left:",
     ["list", "--all"], 0),
]


def run_demo() -> int:
    """Run every DEMO_STEP against a throwaway database. Returns an exit code."""
    print("=" * 70)
    print("Task Manager - guided demo")
    print(f"(the demo pretends it is {DEMO_NOW:%A %Y-%m-%d %H:%M})")
    print("=" * 70)

    failures = 0
    # TemporaryDirectory deletes the folder and the database inside it when the
    # `with` block ends, so the demo never leaves files behind (Day 21).
    with tempfile.TemporaryDirectory(prefix="task_manager_demo_") as folder:
        db_path = str(Path(folder) / "demo.db")
        for explanation, words, expected_code in DEMO_STEPS:
            print(f"\n# {explanation}")
            # shlex.join adds quotes where a shell would need them.
            print(f"$ python main.py {shlex.join(words)}")
            code = main(
                ["--db", db_path, *words],
                clock=lambda: DEMO_NOW,
                stdout=sys.stdout,
                stderr=sys.stdout,  # show errors in order with normal output
            )
            if code != 0:
                print(f"(exit code {code})")
            if code != expected_code:
                failures += 1
                print(f"!! expected exit code {expected_code}, got {code}")

    print("\n" + "=" * 70)
    if failures:
        print(f"Demo finished with {failures} unexpected result(s).")
        return 1
    print("Demo finished. Try it yourself:  python main.py --help")
    return 0


if __name__ == "__main__":
    # sys.argv[1:] is the list of words typed after "python main.py".
    if sys.argv[1:2] == ["--demo"]:
        sys.exit(run_demo())
    sys.exit(main())
