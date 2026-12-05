"""
Tests for task_manager/models.py - Priority, Status, Task and the validators.

Every date-related test uses a FIXED "today" (a Wednesday), so the results
never depend on the day you happen to run the tests.
"""

import dataclasses
import unittest
from datetime import date, datetime

from task_manager.exceptions import ValidationError
from task_manager.models import (
    MAX_TITLE_LENGTH,
    Priority,
    Status,
    Task,
    clean_tags,
    clean_title,
    parse_due,
)

TODAY = date(2026, 12, 2)  # Wednesday


class PriorityTests(unittest.TestCase):
    def test_parse_accepts_names_letters_numbers_and_aliases(self):
        cases = {
            "high": Priority.HIGH, "H": Priority.HIGH, "3": Priority.HIGH, "urgent": Priority.HIGH,
            " Medium ": Priority.MEDIUM, "med": Priority.MEDIUM, 2: Priority.MEDIUM,
            "low": Priority.LOW, "l": Priority.LOW,
        }
        for raw, expected in cases.items():
            # subTest reports EACH failing case separately instead of stopping at the first.
            with self.subTest(raw=raw):
                self.assertIs(Priority.parse(raw), expected)

    def test_parse_returns_priority_objects_unchanged(self):
        self.assertIs(Priority.parse(Priority.LOW), Priority.LOW)

    def test_parse_rejects_unknown_values(self):
        with self.assertRaises(ValidationError):
            Priority.parse("super-important")

    def test_validation_error_is_also_a_value_error(self):
        # Our error inherits from ValueError, so generic handlers still work.
        with self.assertRaises(ValueError):
            Priority.parse("nope")

    def test_label_is_lowercase_name(self):
        self.assertEqual(Priority.HIGH.label, "high")

    def test_priorities_are_ordered_by_value(self):
        self.assertLess(Priority.LOW.value, Priority.MEDIUM.value)
        self.assertLess(Priority.MEDIUM.value, Priority.HIGH.value)


class CleanTitleTests(unittest.TestCase):
    def test_collapses_whitespace(self):
        self.assertEqual(clean_title("  Buy \t milk \n now "), "Buy milk now")

    def test_rejects_empty_and_blank_titles(self):
        for raw in ("", "   ", "\n\t"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValidationError):
                    clean_title(raw)

    def test_length_limit(self):
        self.assertEqual(len(clean_title("x" * MAX_TITLE_LENGTH)), MAX_TITLE_LENGTH)
        with self.assertRaises(ValidationError):
            clean_title("x" * (MAX_TITLE_LENGTH + 1))

    def test_rejects_non_strings(self):
        with self.assertRaises(ValidationError):
            clean_title(42)


class CleanTagsTests(unittest.TestCase):
    def test_lowercases_splits_and_removes_duplicates_in_order(self):
        self.assertEqual(clean_tags(["Work", "home,WORK", " urgent "]), ("work", "home", "urgent"))

    def test_lone_string_is_one_tag_not_letters(self):
        self.assertEqual(clean_tags("work"), ("work",))

    def test_empty_pieces_are_ignored(self):
        self.assertEqual(clean_tags(["a,,b", ""]), ("a", "b"))

    def test_rejects_invalid_tags(self):
        for bad in ("two words", "#hash", "-starts-with-dash", "x" * 31):
            with self.subTest(bad=bad):
                with self.assertRaises(ValidationError):
                    clean_tags([bad])

    def test_allows_digits_dashes_and_underscores(self):
        self.assertEqual(clean_tags(["q4-goals", "home_improvement", "2026"]),
                         ("q4-goals", "home_improvement", "2026"))


class ParseDueTests(unittest.TestCase):
    def test_keywords(self):
        self.assertEqual(parse_due("today", TODAY), TODAY)
        self.assertEqual(parse_due("  TOMORROW ", TODAY), date(2026, 12, 3))

    def test_relative_days(self):
        self.assertEqual(parse_due("+3", TODAY), date(2026, 12, 5))
        self.assertEqual(parse_due("+10d", TODAY), date(2026, 12, 12))
        self.assertEqual(parse_due("+0", TODAY), TODAY)

    def test_weekday_names_mean_the_next_one(self):
        self.assertEqual(parse_due("saturday", TODAY), date(2026, 12, 5))
        self.assertEqual(parse_due("mon", TODAY), date(2026, 12, 7))
        # Today is Wednesday, so "wednesday" means NEXT week, never today.
        self.assertEqual(parse_due("Wed", TODAY), date(2026, 12, 9))

    def test_iso_dates(self):
        self.assertEqual(parse_due("2027-01-15", TODAY), date(2027, 1, 15))

    def test_rejects_nonsense(self):
        for bad in ("someday", "2026-02-30", "+", "", "we", "+3w"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValidationError):
                    parse_due(bad, TODAY)


class TaskTests(unittest.TestCase):
    def test_defaults(self):
        task = Task("Read a book")
        self.assertEqual(task.priority, Priority.MEDIUM)
        self.assertEqual(task.status, Status.TODO)
        self.assertIsNone(task.due)
        self.assertEqual(task.tags, ())
        self.assertIsNone(task.id)

    def test_fields_are_normalised_on_creation(self):
        task = Task("  Read   a book ", tags=["Fun", "fun", "books"])
        self.assertEqual(task.title, "Read a book")
        self.assertEqual(task.tags, ("fun", "books"))

    def test_tasks_are_immutable(self):
        task = Task("Read a book")
        with self.assertRaises(dataclasses.FrozenInstanceError):
            task.title = "Something else"  # type: ignore[misc]

    def test_replace_creates_a_validated_copy(self):
        task = Task("Read a book")
        changed = dataclasses.replace(task, priority=Priority.HIGH)
        self.assertEqual(changed.priority, Priority.HIGH)
        self.assertEqual(task.priority, Priority.MEDIUM)  # original untouched
        with self.assertRaises(ValidationError):
            dataclasses.replace(task, title="   ")

    def test_rejects_wrong_types(self):
        with self.assertRaises(ValidationError):
            Task("x", priority="high")  # type: ignore[arg-type] - must be a Priority
        with self.assertRaises(ValidationError):
            Task("x", status="done")  # type: ignore[arg-type]
        with self.assertRaises(ValidationError):
            Task("x", due=datetime(2026, 12, 2, 9, 0))  # a datetime, not a date

    def test_open_task_cannot_have_completed_at(self):
        with self.assertRaises(ValidationError):
            Task("x", completed_at=datetime(2026, 12, 2, 9, 0))

    def test_overdue_rules(self):
        yesterday = date(2026, 12, 1)
        self.assertTrue(Task("late", due=yesterday).is_overdue(TODAY))
        self.assertFalse(Task("today", due=TODAY).is_overdue(TODAY))
        self.assertFalse(Task("no date").is_overdue(TODAY))
        done = Task("finished", due=yesterday, status=Status.DONE,
                    completed_at=datetime(2026, 12, 1, 18, 0))
        self.assertFalse(done.is_overdue(TODAY))
        self.assertTrue(done.is_done)

    def test_days_until_due(self):
        self.assertEqual(Task("x", due=date(2026, 12, 5)).days_until_due(TODAY), 3)
        self.assertEqual(Task("x", due=date(2026, 11, 30)).days_until_due(TODAY), -2)
        self.assertIsNone(Task("x").days_until_due(TODAY))


if __name__ == "__main__":
    unittest.main()
