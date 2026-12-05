"""
cli.py - the command-line interface: turns typed commands into actions.
=======================================================================

Course links:
    Day 48 - argparse subcommands (add, list, done, ...)
    Day 42 - configuring logging ONCE, in the application entry point
    Day 22 - catching our own exceptions and turning them into exit codes
    Day 16 - small nested functions (closures) passed to a helper
    Day 21 - pathlib for the default database location

The flow of one command
-----------------------
    python main.py add "Buy milk" --priority high
            |
            v
    main(argv)  -> argparse turns the words into an `args` object
            |
            v
    args.handler(args, service, out, err)   e.g. cmd_add()
            |
            v
    TaskService does the work, cmd_add prints the result, returns exit code 0

Every handler RETURNS an exit code instead of calling sys.exit() itself.
Only the very top (main.py / __main__.py) calls sys.exit(). That keeps main()
easy to test: tests call main([...]) and check the returned number.
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from collections.abc import Callable, Sequence
from datetime import datetime
from pathlib import Path
from typing import TextIO

from . import __version__
from .exceptions import TaskManagerError, TaskNotFoundError
from .formatting import format_details, format_stats, format_table, plural
from .models import Status
from .service import SORT_KEYS, UNSET, Clock, TaskService
from .storage import TaskRepository

ENV_DB_VAR = "TASK_MANAGER_DB"     # environment variable that can point to a database
LOG_HANDLER_NAME = "task_manager.cli"

# Type alias for a command handler (Day 39): it receives the parsed args, the
# service, and the output/error streams, and returns an exit code.
Handler = Callable[[argparse.Namespace, TaskService, TextIO, TextIO], int]


# =============================================================================
# Configuration helpers
# =============================================================================
def default_db_path() -> Path:
    """Where tasks live by default: ~/.task_manager/tasks.db

    Path.home() is the user's home folder on every OS
    (C:\\Users\\name on Windows, /home/name on Linux, /Users/name on macOS).
    Keeping data OUTSIDE the code folder means updating or deleting the code
    never deletes your tasks.
    """
    return Path.home() / ".task_manager" / "tasks.db"


def resolve_db_path(cli_value: str | None) -> str:
    """Pick the database: --db option, else $TASK_MANAGER_DB, else the default."""
    # `or` returns the first "truthy" value (Day 6), so empty strings are skipped.
    return cli_value or os.environ.get(ENV_DB_VAR) or str(default_db_path())


def configure_logging(verbose: bool, stream: TextIO) -> None:
    """Send the app's log messages to `stream`. DEBUG level with -v, else WARNING.

    PRO TIP: configure logging in the APPLICATION, never in library modules.
    We attach one named handler to the "task_manager" logger (the parent of
    task_manager.storage, task_manager.service, ...) and replace it on every
    call, so calling main() many times (as the tests do) never duplicates lines.
    """
    app_logger = logging.getLogger("task_manager")
    for handler in list(app_logger.handlers):
        if handler.get_name() == LOG_HANDLER_NAME:
            app_logger.removeHandler(handler)
    handler = logging.StreamHandler(stream)
    handler.set_name(LOG_HANDLER_NAME)
    handler.setFormatter(logging.Formatter("%(levelname)s %(name)s: %(message)s"))
    app_logger.addHandler(handler)
    app_logger.setLevel(logging.DEBUG if verbose else logging.WARNING)
    app_logger.propagate = False  # don't ALSO pass messages up to the root logger


def positive_int(text: str) -> int:
    """argparse `type=` function: accept only whole numbers >= 1 (task ids)."""
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"{text!r} is not a whole number") from None
    if value < 1:
        raise argparse.ArgumentTypeError(f"task ids start at 1, got {value}")
    return value


# =============================================================================
# Command handlers - one small function per command
# =============================================================================
def cmd_add(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    # args.title is a LIST of words (nargs="+"), so `add Buy milk` works without
    # quotes. " ".join() glues the words back into one title.
    task = service.add_task(
        " ".join(args.title),
        priority=args.priority,
        due=args.due,
        tags=args.tag or [],   # args.tag is None when no --tag was given
    )
    print(f"Added task #{task.id}: {task.title}", file=out)
    return 0


def cmd_list(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    # Translate the flags into a status filter: --all -> None (everything).
    if args.all:
        status = None
    elif args.done:
        status = Status.DONE
    else:
        status = Status.TODO
    tasks = service.list_tasks(
        status=status,
        priority=args.priority,
        tag=args.tag,
        overdue_only=args.overdue,
        due_within=args.due_within,
        sort=args.sort,
    )
    print(format_table(tasks, service.today), file=out)
    if tasks:
        print(f"\n{plural(len(tasks), 'task')} shown", file=out)
    return 0


def cmd_show(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    print(format_details(service.get_task(args.id), service.today), file=out)
    return 0


def _for_each_id(ids: Sequence[int], action: Callable[[int], str], out: TextIO, err: TextIO) -> int:
    """Run `action` for every id, printing its message.

    A missing id is reported, but the remaining ids are still processed -
    `done 1 99 2` completes tasks 1 and 2 and reports that 99 doesn't exist.
    The exit code is non-zero if ANY id failed, so scripts can notice.
    """
    exit_code = 0
    for task_id in ids:
        try:
            message = action(task_id)
        except TaskNotFoundError as error:
            print(f"error: {error}", file=err)
            exit_code = error.exit_code
            continue  # skip to the next id
        print(message, file=out)
    return exit_code


def cmd_done(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    # A nested function (Day 16) that _for_each_id calls once per id.
    def complete(task_id: int) -> str:
        task, changed = service.complete_task(task_id)
        if changed:
            return f"Completed task #{task.id}: {task.title}"
        return f"Task #{task.id} was already done"

    return _for_each_id(args.ids, complete, out, err)


def cmd_undo(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    def reopen(task_id: int) -> str:
        task, changed = service.reopen_task(task_id)
        if changed:
            return f"Reopened task #{task.id}: {task.title}"
        return f"Task #{task.id} is already open"

    return _for_each_id(args.ids, reopen, out, err)


def cmd_edit(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    # Work out the three-way meaning of the due options:
    #   --no-due     -> None   (remove the due date)
    #   --due X      -> "X"    (set a new one)
    #   neither      -> UNSET  (leave it alone)
    due: object = UNSET
    if args.no_due:
        due = None
    elif args.due is not None:
        due = args.due
    tags = [] if args.no_tags else args.tag  # [] clears tags, None leaves them

    task = service.edit_task(
        args.id,
        title=args.title,
        priority=args.priority,
        due=due,  # type: ignore[arg-type]
        tags=tags,
    )
    print(f"Updated task #{task.id}.", file=out)
    print(format_details(task, service.today), file=out)
    return 0


def cmd_delete(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    def delete(task_id: int) -> str:
        task = service.delete_task(task_id)
        return f"Deleted task #{task.id}: {task.title}"

    return _for_each_id(args.ids, delete, out, err)


def cmd_search(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    tasks = service.search(" ".join(args.text))
    print(format_table(tasks, service.today), file=out)
    if tasks:
        print(f"\n{plural(len(tasks), 'match', 'matches')}", file=out)
    return 0


def cmd_stats(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    print(format_stats(service.stats()), file=out)
    return 0


def cmd_clear(args: argparse.Namespace, service: TaskService, out: TextIO, err: TextIO) -> int:
    removed = service.clear_completed()
    print(f"Removed {plural(removed, 'completed task')}.", file=out)
    return 0


# =============================================================================
# The argument parser
# =============================================================================
EXAMPLES = """\
examples:
  task_manager add Buy milk --priority high --due tomorrow --tag shopping
  task_manager list                     open tasks, most urgent first
  task_manager list --all --sort due    everything, ordered by due date
  task_manager list --tag work --overdue
  task_manager done 3 4                 complete tasks 3 and 4
  task_manager edit 2 --due friday --priority low
  task_manager search report
  task_manager stats

run it as:  python main.py <command> ...   or   python -m task_manager <command> ...
data file:  ~/.task_manager/tasks.db (change it with --db PATH or $TASK_MANAGER_DB)
"""


def build_parser() -> argparse.ArgumentParser:
    """Describe every command and option the app understands."""
    # Options shared by every command. Adding this "parent" to each subparser
    # lets users write --db either BEFORE or AFTER the command name:
    #     task_manager --db x.db list     and     task_manager list --db x.db
    # PRO TIP: default=SUPPRESS means "don't set the attribute unless the user
    # typed the option", so a subcommand can't overwrite a value the user gave
    # before the command name with its own default.
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", metavar="PATH", default=argparse.SUPPRESS,
                        help=f"database file (default: ${ENV_DB_VAR} or ~/.task_manager/tasks.db)")
    common.add_argument("-v", "--verbose", action="store_true", default=argparse.SUPPRESS,
                        help="show debug logging")

    parser = argparse.ArgumentParser(
        prog="task_manager",
        description="A friendly command-line task manager (Day 50 capstone).",
        epilog=EXAMPLES,
        # RawDescriptionHelpFormatter keeps our hand-made line breaks in EXAMPLES.
        formatter_class=argparse.RawDescriptionHelpFormatter,
        parents=[common],
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    # handler=None means "no command typed"; each subcommand sets its own.
    # GOTCHA: do NOT also write set_defaults(db=None) here. argparse SHARES the
    # option objects between a parent parser and every parser built from it,
    # so set_defaults() would overwrite SUPPRESS for the subcommands too - and
    # `--db x.db list` would silently lose the x.db. main() uses getattr()
    # with a fallback instead.
    parser.set_defaults(handler=None)

    commands = parser.add_subparsers(title="commands", metavar="<command>")

    # --- add ------------------------------------------------------------------
    add = commands.add_parser("add", parents=[common], help="add a new task")
    add.add_argument("title", nargs="+", help="what needs doing (quotes optional)")
    add.add_argument("-p", "--priority", default="medium", help="low, medium or high (default: medium)")
    add.add_argument("-d", "--due", help="YYYY-MM-DD, today, tomorrow, +N days, or a weekday name")
    # action="append" collects every --tag into a list: -t a -t b -> ["a", "b"]
    add.add_argument("-t", "--tag", action="append", help="a tag (repeat, or separate with commas)")
    add.set_defaults(handler=cmd_add)

    # --- list -----------------------------------------------------------------
    lst = commands.add_parser("list", aliases=["ls"], parents=[common],
                              help="list tasks (open ones by default)")
    which = lst.add_mutually_exclusive_group()  # --all and --done can't be combined
    which.add_argument("-a", "--all", action="store_true", help="include completed tasks")
    which.add_argument("--done", action="store_true", help="only completed tasks")
    lst.add_argument("-p", "--priority", help="only this priority")
    lst.add_argument("-t", "--tag", help="only tasks with this tag")
    lst.add_argument("--overdue", action="store_true", help="only overdue tasks")
    lst.add_argument("--due-within", type=int, metavar="DAYS", help="only tasks due in the next DAYS days")
    lst.add_argument("-s", "--sort", choices=sorted(SORT_KEYS), default="smart",
                     help="sort order (default: smart = urgent first)")
    lst.set_defaults(handler=cmd_list)

    # --- show -----------------------------------------------------------------
    show = commands.add_parser("show", parents=[common], help="show every detail of one task")
    show.add_argument("id", type=positive_int)
    show.set_defaults(handler=cmd_show)

    # --- done / undo ----------------------------------------------------------
    done = commands.add_parser("done", parents=[common], help="mark tasks as completed")
    done.add_argument("ids", nargs="+", type=positive_int, metavar="ID")
    done.set_defaults(handler=cmd_done)

    undo = commands.add_parser("undo", parents=[common], help="reopen completed tasks")
    undo.add_argument("ids", nargs="+", type=positive_int, metavar="ID")
    undo.set_defaults(handler=cmd_undo)

    # --- edit -----------------------------------------------------------------
    edit = commands.add_parser("edit", parents=[common], help="change a task")
    edit.add_argument("id", type=positive_int)
    edit.add_argument("--title", help="new title (use quotes for several words)")
    edit.add_argument("-p", "--priority", help="new priority")
    due_group = edit.add_mutually_exclusive_group()
    due_group.add_argument("-d", "--due", help="new due date")
    due_group.add_argument("--no-due", action="store_true", help="remove the due date")
    tag_group = edit.add_mutually_exclusive_group()
    tag_group.add_argument("-t", "--tag", action="append", help="replace ALL tags (repeatable)")
    tag_group.add_argument("--no-tags", action="store_true", help="remove all tags")
    edit.set_defaults(handler=cmd_edit)

    # --- delete ---------------------------------------------------------------
    delete = commands.add_parser("delete", aliases=["rm"], parents=[common], help="delete tasks")
    delete.add_argument("ids", nargs="+", type=positive_int, metavar="ID")
    delete.set_defaults(handler=cmd_delete)

    # --- search / stats / clear -----------------------------------------------
    search = commands.add_parser("search", parents=[common], help="search titles and tags")
    search.add_argument("text", nargs="+")
    search.set_defaults(handler=cmd_search)

    stats = commands.add_parser("stats", parents=[common], help="show a summary")
    stats.set_defaults(handler=cmd_stats)

    clear = commands.add_parser("clear", parents=[common], help="delete ALL completed tasks")
    clear.set_defaults(handler=cmd_clear)

    return parser


# =============================================================================
# Entry point
# =============================================================================
def main(
    argv: Sequence[str] | None = None,
    *,
    clock: Clock | None = None,
    stdout: TextIO | None = None,
    stderr: TextIO | None = None,
) -> int:
    """Run one command and return its exit code.

    argv:   the words after the program name; None means "use sys.argv[1:]".
    clock:  a function returning "now" (tests and the demo pass a fixed time).
    stdout/stderr: where to write output (tests pass io.StringIO objects).
    """
    # GOTCHA: we look up sys.stdout HERE, at call time, instead of writing
    # `stdout: TextIO = sys.stdout` in the signature. Default values are
    # evaluated once, when the function is defined, so a test that swaps
    # sys.stdout later would be ignored.
    out = stdout if stdout is not None else sys.stdout
    err = stderr if stderr is not None else sys.stderr

    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exit_request:
        # argparse calls sys.exit() itself for --help, --version (code 0) and
        # for usage errors (code 2, after printing a message). We turn that
        # back into a return value so main() ALWAYS returns an int.
        code = exit_request.code
        return code if isinstance(code, int) else (0 if code is None else 1)

    if args.handler is None:  # no command typed: show the help text
        parser.print_help(out)
        return 0

    # The shared options only exist on `args` if the user typed them
    # (default=SUPPRESS), so read them with getattr() and a fallback value.
    configure_logging(getattr(args, "verbose", False), err)
    db_path = resolve_db_path(getattr(args, "db", None))
    handler: Handler = args.handler
    try:
        # The `with` block guarantees the database is closed, even on errors.
        with TaskRepository(db_path) as repository:
            service = TaskService(repository, clock=clock or datetime.now)
            return handler(args, service, out, err)
    except TaskManagerError as error:
        # One place turns every expected error into a friendly message plus
        # the exit code that belongs to that error type (see exceptions.py).
        print(f"error: {error}", file=err)
        return error.exit_code
    except KeyboardInterrupt:
        # Ctrl+C: exit quietly instead of dumping a traceback. 130 is the
        # conventional exit code for "terminated by Ctrl+C" on Unix shells.
        print("\ninterrupted", file=err)
        return 130
