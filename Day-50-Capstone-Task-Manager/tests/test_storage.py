"""
Tests for task_manager/storage.py - the SQLite repository.

Most tests use ":memory:" databases: they're created fresh for each test,
are very fast, and never touch your disk. The persistence tests use a
temporary folder that is deleted afterwards.
"""

import tempfile
import unittest
from dataclasses import replace
from datetime import date, datetime
from pathlib import Path

from task_manager.exceptions import StorageError, TaskNotFoundError
from task_manager.models import Priority, Status, Task
from task_manager.storage import SCHEMA_VERSION, TaskRepository

CREATED = datetime(2026, 12, 2, 9, 0)


def make_task(title="Task", **fields):
    """Small factory so each test only spells out the fields it cares about."""
    fields.setdefault("created_at", CREATED)
    return Task(title, **fields)


class RepositoryTestCase(unittest.TestCase):
    """Base class: every test gets a brand-new in-memory repository."""

    def setUp(self):
        self.repo = TaskRepository(":memory:")
        # addCleanup runs after the test, even if the test fails.
        self.addCleanup(self.repo.close)


class AddAndGetTests(RepositoryTestCase):
    def test_add_assigns_increasing_ids(self):
        first = self.repo.add(make_task("one"))
        second = self.repo.add(make_task("two"))
        self.assertEqual((first.id, second.id), (1, 2))

    def test_round_trip_keeps_every_field(self):
        original = make_task(
            "Write report",
            priority=Priority.HIGH,
            due=date(2026, 12, 24),
            tags=("work", "q4"),
            status=Status.DONE,
            completed_at=datetime(2026, 12, 3, 17, 30),
        )
        saved = self.repo.add(original)
        loaded = self.repo.get(saved.id)
        # Dataclasses compare field by field, so one assertEqual checks everything.
        self.assertEqual(loaded, saved)

    def test_none_values_round_trip(self):
        saved = self.repo.add(make_task("plain"))
        loaded = self.repo.get(saved.id)
        self.assertIsNone(loaded.due)
        self.assertIsNone(loaded.completed_at)
        self.assertEqual(loaded.tags, ())

    def test_get_missing_task_raises_with_the_id(self):
        with self.assertRaises(TaskNotFoundError) as context:
            self.repo.get(42)
        self.assertEqual(context.exception.task_id, 42)
        self.assertIn("#42", str(context.exception))

    def test_task_without_created_at_is_refused(self):
        with self.assertRaises(StorageError):
            self.repo.add(Task("no timestamp"))

    def test_sql_injection_is_stored_as_plain_text(self):
        evil = "x'); DROP TABLE tasks; --"
        saved = self.repo.add(make_task(evil))
        self.assertEqual(self.repo.get(saved.id).title, evil)
        self.assertEqual(len(self.repo.find()), 1)  # the table still exists


class FindTests(RepositoryTestCase):
    def setUp(self):
        super().setUp()
        self.repo.add(make_task("Write report", priority=Priority.HIGH, tags=("work",)))
        self.repo.add(make_task("Do homework", tags=("homework", "school")))
        self.repo.add(make_task("Water plants", priority=Priority.LOW, tags=("home",)))
        self.repo.add(make_task("Grow 100% organic tomatoes", tags=("q4_goals",)))
        self.repo.add(make_task("Do 1000 pushups", tags=("q4-goals",)))
        self.repo.add(make_task("Old chore", status=Status.DONE, completed_at=CREATED, tags=("home",)))

    def titles(self, tasks):
        return [task.title for task in tasks]

    def test_no_filters_returns_everything_in_id_order(self):
        self.assertEqual([t.id for t in self.repo.find()], [1, 2, 3, 4, 5, 6])

    def test_filter_by_status(self):
        self.assertEqual(self.titles(self.repo.find(status=Status.DONE)), ["Old chore"])
        self.assertEqual(len(self.repo.find(status=Status.TODO)), 5)

    def test_filter_by_priority(self):
        self.assertEqual(self.titles(self.repo.find(priority=Priority.HIGH)), ["Write report"])

    def test_tag_filter_matches_whole_tags_only(self):
        # "home" must not match the "homework" tag.
        self.assertEqual(self.titles(self.repo.find(tag="home")), ["Water plants", "Old chore"])

    def test_underscore_in_tag_is_not_a_wildcard(self):
        # In LIKE patterns "_" matches any character - unless escaped.
        self.assertEqual(self.titles(self.repo.find(tag="q4_goals")), ["Grow 100% organic tomatoes"])

    def test_text_search_is_case_insensitive_and_checks_tags(self):
        self.assertEqual(self.titles(self.repo.find(text="WATER")), ["Water plants"])
        self.assertEqual(self.titles(self.repo.find(text="school")), ["Do homework"])

    def test_percent_sign_is_matched_literally(self):
        self.assertEqual(self.titles(self.repo.find(text="100%")), ["Grow 100% organic tomatoes"])

    def test_filters_combine_with_and(self):
        found = self.repo.find(status=Status.TODO, tag="home")
        self.assertEqual(self.titles(found), ["Water plants"])


class UpdateAndDeleteTests(RepositoryTestCase):
    def test_update_persists_changes(self):
        saved = self.repo.add(make_task("Draft"))
        self.repo.update(replace(saved, title="Final", priority=Priority.HIGH))
        loaded = self.repo.get(saved.id)
        self.assertEqual((loaded.title, loaded.priority), ("Final", Priority.HIGH))

    def test_update_missing_task_raises(self):
        ghost = replace(make_task("ghost"), id=99)
        with self.assertRaises(TaskNotFoundError):
            self.repo.update(ghost)

    def test_update_without_id_raises(self):
        with self.assertRaises(StorageError):
            self.repo.update(make_task("never saved"))

    def test_delete(self):
        saved = self.repo.add(make_task("Temporary"))
        self.repo.delete(saved.id)
        with self.assertRaises(TaskNotFoundError):
            self.repo.get(saved.id)

    def test_delete_missing_task_raises(self):
        with self.assertRaises(TaskNotFoundError):
            self.repo.delete(7)

    def test_delete_completed_returns_count(self):
        self.repo.add(make_task("open"))
        self.repo.add(make_task("done 1", status=Status.DONE, completed_at=CREATED))
        self.repo.add(make_task("done 2", status=Status.DONE, completed_at=CREATED))
        self.assertEqual(self.repo.delete_completed(), 2)
        self.assertEqual([t.title for t in self.repo.find()], ["open"])


class FileDatabaseTests(unittest.TestCase):
    def test_data_survives_closing_and_reopening(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tasks.db"
            with TaskRepository(path) as repo:
                saved = repo.add(make_task("Persist me", tags=("keep",)))
            # The first connection is closed now - open a new one.
            with TaskRepository(path) as repo:
                self.assertEqual(repo.get(saved.id), saved)

    def test_missing_parent_folders_are_created(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "nested" / "deeper" / "tasks.db"
            with TaskRepository(path):
                pass
            self.assertTrue(path.exists())

    def test_schema_version_is_recorded(self):
        with TaskRepository(":memory:") as repo:
            (version,) = repo._conn.execute("PRAGMA user_version").fetchone()
        self.assertEqual(version, SCHEMA_VERSION)

    def test_unopenable_path_raises_storage_error(self):
        with tempfile.TemporaryDirectory() as folder:
            # A FOLDER can't be opened as a database file.
            with self.assertRaises(StorageError):
                TaskRepository(Path(folder))


if __name__ == "__main__":
    unittest.main()
