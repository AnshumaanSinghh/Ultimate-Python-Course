"""
Tests for task_manager/cli.py - the command line, tested end to end.

cli.main() returns an exit code and accepts its output streams as
arguments, so we can run whole commands inside the test and inspect what
they printed - no subprocesses needed (except one smoke test at the end).
"""

import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

from task_manager import __version__
from task_manager.cli import ENV_DB_VAR, build_parser, default_db_path, main, resolve_db_path
from task_manager.storage import TaskRepository

FIXED_NOW = datetime(2026, 12, 2, 9, 0)
DAY_FOLDER = Path(__file__).resolve().parent.parent  # the Day-50 folder


class CliTestCase(unittest.TestCase):
    def setUp(self):
        # A fresh temporary folder (and so a fresh database) for every test.
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.db = str(Path(self.folder.name) / "tasks.db")
        # Safety net: even if a bug made the CLI ignore --db, it would fall back
        # to this temporary file - never to the real ~/.task_manager database.
        env_patch = mock.patch.dict(os.environ, {ENV_DB_VAR: str(Path(self.folder.name) / "fallback.db")})
        env_patch.start()
        self.addCleanup(env_patch.stop)

    def run_cli(self, *argv):
        """Run one command against the test database. Returns (code, stdout, stderr)."""
        out, err = io.StringIO(), io.StringIO()
        code = main(["--db", self.db, *argv], clock=lambda: FIXED_NOW, stdout=out, stderr=err)
        return code, out.getvalue(), err.getvalue()


class BasicCommandTests(CliTestCase):
    def test_add_then_list(self):
        code, out, _ = self.run_cli("add", "Buy", "milk", "-p", "high", "-d", "tomorrow", "-t", "shop")
        self.assertEqual(code, 0)
        self.assertIn("Added task #1: Buy milk", out)

        code, out, _ = self.run_cli("list")
        self.assertEqual(code, 0)
        self.assertIn("Buy milk", out)
        self.assertIn("2026-12-03 (tomorrow)", out)
        self.assertIn("1 task shown", out)

    def test_empty_list(self):
        code, out, _ = self.run_cli("list")
        self.assertEqual((code, out.strip()), (0, "No tasks found."))

    def test_ls_alias_and_done_filter(self):
        self.run_cli("add", "One")
        self.run_cli("add", "Two")
        self.run_cli("done", "2")
        _, out, _ = self.run_cli("ls", "--done")
        self.assertIn("Two", out)
        self.assertNotIn("One", out)

    def test_show(self):
        self.run_cli("add", "Details please", "-t", "a,b")
        code, out, _ = self.run_cli("show", "1")
        self.assertEqual(code, 0)
        self.assertIn("Task #1: Details please", out)
        self.assertIn("Tags:      a, b", out)

    def test_done_and_undo(self):
        self.run_cli("add", "Toggle me")
        self.assertIn("Completed task #1", self.run_cli("done", "1")[1])
        self.assertIn("already done", self.run_cli("done", "1")[1])
        self.assertIn("Reopened task #1", self.run_cli("undo", "1")[1])
        self.assertIn("already open", self.run_cli("undo", "1")[1])

    def test_edit(self):
        self.run_cli("add", "Old title", "-d", "today", "-t", "x")
        code, out, _ = self.run_cli("edit", "1", "--title", "New title", "--no-due", "--no-tags")
        self.assertEqual(code, 0)
        self.assertIn("Task #1: New title", out)
        self.assertIn("Due:       -", out)
        self.assertIn("Tags:      -", out)

    def test_delete_with_rm_alias(self):
        self.run_cli("add", "Delete me")
        code, out, _ = self.run_cli("rm", "1")
        self.assertEqual(code, 0)
        self.assertIn("Deleted task #1: Delete me", out)
        self.assertIn("No tasks found.", self.run_cli("list", "--all")[1])

    def test_search_stats_and_clear(self):
        self.run_cli("add", "Learn regex", "-t", "python")
        self.run_cli("add", "Learn SQL")
        self.run_cli("done", "2")
        _, out, _ = self.run_cli("search", "regex")
        self.assertIn("1 match", out)
        _, out, _ = self.run_cli("stats")
        self.assertIn("2 total, 1 open, 1 done", out)
        _, out, _ = self.run_cli("clear")
        self.assertIn("Removed 1 completed task.", out)

    def test_no_command_prints_help(self):
        code, out, _ = self.run_cli()
        self.assertEqual(code, 0)
        self.assertIn("usage:", out)


class ErrorHandlingTests(CliTestCase):
    def test_missing_task_exit_code_3(self):
        code, out, err = self.run_cli("show", "42")
        self.assertEqual(code, 3)
        self.assertEqual(out, "")
        self.assertIn("error: Task #42 not found", err)

    def test_invalid_input_exit_code_2(self):
        code, _, err = self.run_cli("add", "Party", "--due", "someday")
        self.assertEqual(code, 2)
        self.assertIn("Invalid due date", err)

    def test_done_keeps_going_after_a_missing_id(self):
        self.run_cli("add", "A")
        self.run_cli("add", "B")
        code, out, err = self.run_cli("done", "1", "99", "2")
        self.assertEqual(code, 3)  # non-zero because 99 failed...
        self.assertIn("Completed task #1", out)  # ...but 1 and 2 were still completed
        self.assertIn("Completed task #2", out)
        self.assertIn("Task #99 not found", err)

    def test_edit_without_changes(self):
        self.run_cli("add", "A")
        code, _, err = self.run_cli("edit", "1")
        self.assertEqual(code, 2)
        self.assertIn("Nothing to change", err)

    def test_argparse_usage_errors_return_2(self):
        # argparse prints its own messages straight to sys.stderr, so capture it.
        for argv in (["show", "abc"], ["show", "0"], ["list", "--all", "--done"], ["fly"]):
            with self.subTest(argv=argv):
                with contextlib.redirect_stderr(io.StringIO()) as captured:
                    code, _, _ = self.run_cli(*argv)
                self.assertEqual(code, 2)
                self.assertIn("usage:", captured.getvalue())

    def test_version(self):
        with contextlib.redirect_stdout(io.StringIO()) as captured:
            code, _, _ = self.run_cli("--version")
        self.assertEqual(code, 0)
        self.assertIn(__version__, captured.getvalue())


class ConfigurationTests(CliTestCase):
    def test_parser_keeps_db_before_or_after_the_command(self):
        # Regression test: argparse shares option objects between parent and
        # sub-parsers, and a misplaced set_defaults() once made the value given
        # BEFORE the command vanish.
        parser = build_parser()
        self.assertEqual(parser.parse_args(["--db", "a.db", "list"]).db, "a.db")
        self.assertEqual(parser.parse_args(["list", "--db", "b.db"]).db, "b.db")
        self.assertFalse(hasattr(parser.parse_args(["list"]), "db"))  # not typed -> absent

    def test_db_option_works_after_the_command_too(self):
        out = io.StringIO()
        main(["add", "Placed after", "--db", self.db], clock=lambda: FIXED_NOW, stdout=out)
        with TaskRepository(self.db) as repo:
            self.assertEqual(repo.get(1).title, "Placed after")

    def test_environment_variable_selects_database(self):
        # mock.patch.dict changes os.environ only inside the `with` block.
        with mock.patch.dict(os.environ, {ENV_DB_VAR: self.db}):
            code = main(["add", "From env"], clock=lambda: FIXED_NOW, stdout=io.StringIO())
        self.assertEqual(code, 0)
        with TaskRepository(self.db) as repo:
            self.assertEqual(repo.get(1).title, "From env")

    def test_resolve_db_path_precedence(self):
        with mock.patch.dict(os.environ, {ENV_DB_VAR: "from-env.db"}):
            self.assertEqual(resolve_db_path("from-cli.db"), "from-cli.db")
            self.assertEqual(resolve_db_path(None), "from-env.db")
        # Remove ONLY our variable. (Clearing everything would also remove
        # HOME/USERPROFILE, and then Path.home() itself fails.)
        expected_default = str(default_db_path())
        without_var = {k: v for k, v in os.environ.items() if k != ENV_DB_VAR}
        with mock.patch.dict(os.environ, without_var, clear=True):
            self.assertEqual(resolve_db_path(None), expected_default)

    def test_default_database_lives_in_home_folder(self):
        path = default_db_path()
        self.assertEqual(path.name, "tasks.db")
        self.assertEqual(path.parent.parent, Path.home())

    def test_verbose_flag_shows_debug_logs(self):
        out, err = io.StringIO(), io.StringIO()
        main(["--db", self.db, "-v", "add", "Logged"], clock=lambda: FIXED_NOW, stdout=out, stderr=err)
        self.assertIn("DEBUG task_manager.storage", err.getvalue())
        # Without -v, nothing is logged.
        quiet_err = io.StringIO()
        main(["--db", self.db, "list"], clock=lambda: FIXED_NOW, stdout=io.StringIO(), stderr=quiet_err)
        self.assertEqual(quiet_err.getvalue(), "")


class PackageEntryPointTests(unittest.TestCase):
    def test_python_dash_m_task_manager(self):
        # A real subprocess, exactly like a user typing the command.
        result = subprocess.run(
            [sys.executable, "-m", "task_manager", "--version"],
            cwd=DAY_FOLDER,
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"task_manager {__version__}", result.stdout)


if __name__ == "__main__":
    unittest.main()
