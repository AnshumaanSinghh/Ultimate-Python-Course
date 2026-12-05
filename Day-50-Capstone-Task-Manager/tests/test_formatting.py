"""
Tests for task_manager/formatting.py - pure functions that build text.

Pure functions (same input -> same output, no side effects) are the easiest
code in the world to test: call, compare, done.
"""

import unittest
from datetime import date, datetime

from task_manager.formatting import (
    describe_due,
    format_details,
    format_stats,
    format_table,
    plural,
    progress_bar,
    shorten,
)
from task_manager.models import Priority, Status, Task
from task_manager.service import Stats

TODAY = date(2026, 12, 2)


class SmallHelperTests(unittest.TestCase):
    def test_shorten(self):
        self.assertEqual(shorten("short", 10), "short")
        self.assertEqual(shorten("exactly10!", 10), "exactly10!")
        self.assertEqual(shorten("Read the whole Python documentation", 20), "Read the whole Py...")

    def test_plural(self):
        self.assertEqual(plural(1, "task"), "1 task")
        self.assertEqual(plural(0, "task"), "0 tasks")
        self.assertEqual(plural(2, "match", "matches"), "2 matches")

    def test_progress_bar(self):
        self.assertEqual(progress_bar(0.5, 10), "[#####.....]  50%")
        self.assertEqual(progress_bar(0.0, 4), "[....]   0%")
        self.assertEqual(progress_bar(1.0, 4), "[####] 100%")
        self.assertEqual(progress_bar(7.0, 4), "[####] 100%")  # clamped


class DescribeDueTests(unittest.TestCase):
    def test_relative_descriptions(self):
        cases = {
            None: "-",
            date(2026, 11, 30): "2026-11-30 (2d late)",
            TODAY: "2026-12-02 (today)",
            date(2026, 12, 3): "2026-12-03 (tomorrow)",
            date(2026, 12, 9): "2026-12-09 (in 7d)",
        }
        for due, expected in cases.items():
            with self.subTest(due=due):
                self.assertEqual(describe_due(Task("x", due=due), TODAY), expected)

    def test_done_tasks_show_plain_date(self):
        task = Task("x", due=date(2026, 11, 30), status=Status.DONE,
                    completed_at=datetime(2026, 11, 29, 10, 0))
        self.assertEqual(describe_due(task, TODAY), "2026-11-30")


class TableAndDetailsTests(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            Task("Write report", priority=Priority.HIGH, due=TODAY, tags=("work",), id=1),
            Task("Water plants", priority=Priority.LOW, id=12),
        ]

    def test_empty_table(self):
        self.assertEqual(format_table([], TODAY), "No tasks found.")

    def test_table_layout(self):
        lines = format_table(self.tasks, TODAY).splitlines()
        self.assertEqual(len(lines), 4)  # header, divider, two rows
        self.assertTrue(lines[0].startswith("ID  Done  Priority"))
        self.assertTrue(set(lines[1]) <= {"-", " "})
        # IDs are right-aligned so the digits line up.
        self.assertTrue(lines[2].startswith(" 1  [ ]"))
        self.assertTrue(lines[3].startswith("12  [ ]"))
        self.assertIn("2026-12-02 (today)", lines[2])
        self.assertTrue(lines[3].rstrip().endswith("-"))  # no tags -> "-"

    def test_long_titles_are_shortened_in_tables(self):
        task = Task("word " * 20, id=1)
        self.assertIn("...", format_table([task], TODAY))

    def test_details(self):
        task = Task("Write report", priority=Priority.HIGH, due=TODAY, tags=("work", "q4"),
                    id=1, created_at=datetime(2026, 12, 1, 8, 30))
        text = format_details(task, TODAY)
        self.assertEqual(text.splitlines()[0], "Task #1: Write report")
        self.assertIn("Priority:  high", text)
        self.assertIn("Tags:      work, q4", text)
        self.assertIn("Created:   2026-12-01 08:30", text)
        self.assertIn("Completed: -", text)

    def test_stats_text(self):
        stats = Stats(total=4, pending=3, done=1, overdue=1, due_today=2,
                      pending_by_priority={"high": 2, "medium": 1, "low": 0})
        text = format_stats(stats)
        self.assertIn("4 total, 3 open, 1 done", text)
        self.assertIn("25%", text)
        self.assertIn("high 2 | medium 1 | low 0", text)

    def test_output_is_plain_ascii(self):
        text = format_table(self.tasks, TODAY) + format_details(self.tasks[0], TODAY)
        self.assertTrue(text.isascii())


if __name__ == "__main__":
    unittest.main()
