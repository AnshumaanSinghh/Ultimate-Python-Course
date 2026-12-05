"""
Tests for task_manager/service.py - the business rules.

The service gets a FAKE clock: a function returning whatever time the test
stores in self.now. Tests can even move time forward (self.now = ...) to
check behaviour like "completing twice keeps the first completion time".
"""

import unittest
from datetime import date, datetime

from task_manager.exceptions import TaskNotFoundError, ValidationError
from task_manager.models import Priority, Status
from task_manager.service import TaskService
from task_manager.storage import TaskRepository

# Microseconds on purpose: the service should strip them.
START = datetime(2026, 12, 2, 9, 0, 0, 123456)  # Wednesday morning
TODAY = START.date()


class ServiceTestCase(unittest.TestCase):
    def setUp(self):
        self.now = START
        self.repo = TaskRepository(":memory:")
        self.addCleanup(self.repo.close)
        # The lambda looks up self.now every time it is called, so changing
        # self.now inside a test "moves the clock".
        self.service = TaskService(self.repo, clock=lambda: self.now)


class AddTaskTests(ServiceTestCase):
    def test_add_with_friendly_values(self):
        task = self.service.add_task("Ship it", priority="h", due="+2", tags="Work")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.priority, Priority.HIGH)
        self.assertEqual(task.due, date(2026, 12, 4))
        self.assertEqual(task.tags, ("work",))
        self.assertEqual(task.created_at, datetime(2026, 12, 2, 9, 0, 0))  # no microseconds

    def test_add_accepts_real_date_objects(self):
        task = self.service.add_task("Party", due=date(2026, 12, 31))
        self.assertEqual(task.due, date(2026, 12, 31))

    def test_invalid_input_raises_and_saves_nothing(self):
        for kwargs in ({"priority": "extreme"}, {"due": "someday"}, {"tags": ["bad tag"]}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValidationError):
                    self.service.add_task("Broken", **kwargs)
        with self.assertRaises(ValidationError):
            self.service.add_task("   ")
        self.assertEqual(self.service.list_tasks(status=None), [])


class ListTasksTests(ServiceTestCase):
    def setUp(self):
        super().setUp()
        add = self.service.add_task
        self.low = add("Low, no date", priority="low")                          # id 1
        self.high_later = add("High, later", priority="high", due="+5")         # id 2
        self.overdue = add("Medium, overdue", due="2026-11-30", tags=["home"])  # id 3
        self.high_today = add("High, today", priority="high", due="today", tags=["work"])  # id 4
        self.done = add("High, done", priority="high", due="+1")                # id 5
        self.service.complete_task(self.done.id)

    def ids(self, tasks):
        return [task.id for task in tasks]

    def test_default_shows_open_tasks_in_smart_order(self):
        # overdue first, then high priority (sooner due first), then low.
        self.assertEqual(self.ids(self.service.list_tasks()), [3, 4, 2, 1])

    def test_status_none_includes_done_tasks_last(self):
        self.assertEqual(self.ids(self.service.list_tasks(status=None)), [3, 4, 2, 1, 5])

    def test_only_done(self):
        self.assertEqual(self.ids(self.service.list_tasks(status=Status.DONE)), [5])

    def test_other_sort_orders(self):
        self.assertEqual(self.ids(self.service.list_tasks(sort="due")), [3, 4, 2, 1])
        self.assertEqual(self.ids(self.service.list_tasks(sort="priority")), [4, 2, 3, 1])
        self.assertEqual(self.ids(self.service.list_tasks(sort="created")), [1, 2, 3, 4])
        self.assertEqual(self.ids(self.service.list_tasks(sort="title")), [2, 4, 1, 3])

    def test_unknown_sort_raises(self):
        with self.assertRaises(ValidationError):
            self.service.list_tasks(sort="random")

    def test_filters(self):
        self.assertEqual(self.ids(self.service.list_tasks(priority="high")), [4, 2])
        self.assertEqual(self.ids(self.service.list_tasks(tag="WORK")), [4])
        self.assertEqual(self.ids(self.service.list_tasks(overdue_only=True)), [3])

    def test_due_within_includes_overdue_and_skips_undated(self):
        self.assertEqual(self.ids(self.service.list_tasks(due_within=0)), [3, 4])
        self.assertEqual(self.ids(self.service.list_tasks(due_within=5)), [3, 4, 2])

    def test_negative_due_within_raises(self):
        with self.assertRaises(ValidationError):
            self.service.list_tasks(due_within=-1)

    def test_overdue_changes_as_time_passes(self):
        self.now = datetime(2026, 12, 10, 9, 0)  # jump a week ahead
        # Now 2, 3 and 4 are ALL overdue, so priority decides the order again.
        self.assertEqual(self.ids(self.service.list_tasks(overdue_only=True)), [4, 2, 3])

    def test_search_includes_done_tasks_and_tags(self):
        self.assertEqual(self.ids(self.service.search("high")), [4, 2, 5])
        self.assertEqual(self.ids(self.service.search("home")), [3])

    def test_empty_search_raises(self):
        with self.assertRaises(ValidationError):
            self.service.search("   ")


class CompleteAndReopenTests(ServiceTestCase):
    def test_complete_records_time(self):
        task = self.service.add_task("Finish me")
        done, changed = self.service.complete_task(task.id)
        self.assertTrue(changed)
        self.assertEqual(done.status, Status.DONE)
        self.assertEqual(done.completed_at, datetime(2026, 12, 2, 9, 0))

    def test_completing_twice_is_harmless_and_keeps_first_time(self):
        task = self.service.add_task("Finish me")
        first, _ = self.service.complete_task(task.id)
        self.now = datetime(2026, 12, 5, 12, 0)
        again, changed = self.service.complete_task(task.id)
        self.assertFalse(changed)
        self.assertEqual(again.completed_at, first.completed_at)

    def test_reopen_clears_completion(self):
        task = self.service.add_task("Oops, not done")
        self.service.complete_task(task.id)
        reopened, changed = self.service.reopen_task(task.id)
        self.assertTrue(changed)
        self.assertEqual(reopened.status, Status.TODO)
        self.assertIsNone(reopened.completed_at)
        _, changed_again = self.service.reopen_task(task.id)
        self.assertFalse(changed_again)

    def test_missing_ids_raise(self):
        with self.assertRaises(TaskNotFoundError):
            self.service.complete_task(99)
        with self.assertRaises(TaskNotFoundError):
            self.service.reopen_task(99)


class EditTaskTests(ServiceTestCase):
    def setUp(self):
        super().setUp()
        self.task = self.service.add_task("Original", priority="low", due="+3", tags=["a", "b"])

    def test_only_given_fields_change(self):
        edited = self.service.edit_task(self.task.id, priority="high")
        self.assertEqual(edited.priority, Priority.HIGH)
        self.assertEqual(edited.title, "Original")
        self.assertEqual(edited.due, self.task.due)       # left alone (UNSET)
        self.assertEqual(edited.tags, ("a", "b"))

    def test_due_none_removes_the_date_and_strings_are_parsed(self):
        self.assertIsNone(self.service.edit_task(self.task.id, due=None).due)
        self.assertEqual(self.service.edit_task(self.task.id, due="tomorrow").due, date(2026, 12, 3))

    def test_title_and_tags(self):
        edited = self.service.edit_task(self.task.id, title="  New   title ", tags=[])
        self.assertEqual(edited.title, "New title")
        self.assertEqual(edited.tags, ())

    def test_changes_are_saved(self):
        self.service.edit_task(self.task.id, title="Saved")
        self.assertEqual(self.service.get_task(self.task.id).title, "Saved")

    def test_no_changes_raises(self):
        with self.assertRaises(ValidationError):
            self.service.edit_task(self.task.id)

    def test_invalid_change_leaves_task_untouched(self):
        with self.assertRaises(ValidationError):
            self.service.edit_task(self.task.id, title="")
        self.assertEqual(self.service.get_task(self.task.id), self.task)


class DeleteAndStatsTests(ServiceTestCase):
    def test_delete_returns_the_deleted_task(self):
        task = self.service.add_task("Bye")
        deleted = self.service.delete_task(task.id)
        self.assertEqual(deleted.title, "Bye")
        with self.assertRaises(TaskNotFoundError):
            self.service.get_task(task.id)

    def test_clear_completed(self):
        keep = self.service.add_task("Keep")
        gone = self.service.add_task("Gone")
        self.service.complete_task(gone.id)
        self.assertEqual(self.service.clear_completed(), 1)
        self.assertEqual([t.id for t in self.service.list_tasks(status=None)], [keep.id])

    def test_stats(self):
        self.service.add_task("Overdue", priority="high", due="2026-12-01")
        self.service.add_task("Today", due="today")
        self.service.add_task("Someday", priority="low")
        finished = self.service.add_task("Finished", priority="high")
        self.service.complete_task(finished.id)

        stats = self.service.stats()
        self.assertEqual((stats.total, stats.pending, stats.done), (4, 3, 1))
        self.assertEqual((stats.overdue, stats.due_today), (1, 1))
        self.assertAlmostEqual(stats.completion_rate, 0.25)
        # Keys always appear, highest priority first, counting OPEN tasks only.
        self.assertEqual(stats.pending_by_priority, {"high": 1, "medium": 1, "low": 1})

    def test_stats_for_empty_list(self):
        stats = self.service.stats()
        self.assertEqual(stats.total, 0)
        self.assertEqual(stats.completion_rate, 0.0)  # no ZeroDivisionError


if __name__ == "__main__":
    unittest.main()
