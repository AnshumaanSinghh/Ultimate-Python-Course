"""
Day 30 - Project: Expense Tracker (STARTER)
==========================================

This is YOUR file. Build the expense tracker here, one function at a time,
following the build plan in README.md.

How to work
-----------
1. Pick the next TODO function (they're in build-plan order).
2. Replace `pass  # TODO...` with your code.
3. Check your progress at any time:

       python starter.py --demo      # progress report: which functions work
       python starter.py             # try the interactive app

4. Stuck? Re-read the README hints, then compare with solution.py.

Rules of the project: use only what you learned in Days 1-29 (functions,
lists, dicts, files, JSON, exceptions, datetime). No classes yet!
"""

import csv
import json
import math
import os
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path

DEFAULT_FILE = "expenses.json"
DATA_VERSION = 1
MAX_AMOUNT = 1_000_000
MAX_CATEGORY_LENGTH = 20
DATE_FORMAT = "%Y-%m-%d"
MONTH_FORMAT = "%Y-%m"


class DataFileError(Exception):
    """Raise this when the data file exists but can't be understood."""


# =============================================================================
# MILESTONE 1 - Validation
# Each function returns a CLEAN value or raises ValueError("friendly message").
# =============================================================================
def parse_amount(text):
    """Turn text like '12.5' or ' $1,250 ' into a float rounded to 2 decimals.

    Rules:
      - strip spaces, remove commas and a leading '$'
      - not a number            -> ValueError
      - nan / inf               -> ValueError   (hint: math.isfinite)
      - zero or negative        -> ValueError
      - bigger than MAX_AMOUNT  -> ValueError

    >>> parse_amount(" $1,250.5 ")
    1250.5
    """
    pass  # TODO: write your code here


def parse_date(text, today=None):
    """Return an ISO date string 'YYYY-MM-DD'.

      - '' or 'today'           -> today's date (use `today` if given, else date.today())
      - '2026-12-02'            -> '2026-12-02'
      - invalid (2026-02-30)    -> ValueError   (hint: datetime.strptime)
      - in the future           -> ValueError
    """
    pass  # TODO: write your code here


def parse_month(text):
    """Validate a month like '2026-12' and return it. Invalid -> ValueError."""
    pass  # TODO: write your code here


def normalize_category(text):
    """Return a clean category: trimmed, lower-case, inner spaces squeezed.

      '  Eating   Out ' -> 'eating out'
      ''                -> ValueError
      longer than MAX_CATEGORY_LENGTH -> ValueError
    """
    pass  # TODO: write your code here


# =============================================================================
# MILESTONE 2 - Storage
# =============================================================================
def load_expenses(path):
    """Return the list of expense dicts stored in the JSON file at `path`.

      - file doesn't exist   -> return []
      - file isn't valid JSON -> raise DataFileError with a helpful message
    File format: {"version": 1, "expenses": [ {...}, {...} ]}
    """
    pass  # TODO: write your code here


def save_expenses(path, expenses):
    """Write {"version": DATA_VERSION, "expenses": expenses} to `path` as JSON.

    Return the path. (Pro: write to a .tmp file first, then os.replace it.)
    """
    pass  # TODO: write your code here


# =============================================================================
# MILESTONE 3 - Core logic (no input() or print() in these!)
# =============================================================================
def add_expense(expenses, amount, category, date_text="", note="", today=None):
    """Validate the inputs, append a dict to `expenses`, and return that dict.

    The dict has keys: id, date, category, amount, note.
    id = (biggest existing id) + 1, or 1 for the first expense.
    If any input is invalid, raise ValueError and DON'T modify the list.
    """
    pass  # TODO: write your code here


def delete_expense(expenses, expense_id):
    """Remove the expense with this id and return it. Return None if not found."""
    pass  # TODO: write your code here


def filter_expenses(expenses, category=None, month=None):
    """Return a new list (sorted by date) matching an optional category and month."""
    pass  # TODO: write your code here


def total_amount(expenses):
    """Return the sum of the amounts, rounded to 2 decimals."""
    pass  # TODO: write your code here


def totals_by_category(expenses):
    """Return {category: total}, ordered from biggest total to smallest."""
    pass  # TODO: write your code here


# =============================================================================
# MILESTONE 4 - Formatting (return strings; let the caller print them)
# =============================================================================
def format_table(expenses):
    """Return a text table with columns ID, Date, Category, Amount, Note
    and a TOTAL line. Return '(no expenses)' for an empty list."""
    pass  # TODO: write your code here


def bar_chart(totals, width=30):
    """Return a list of lines like 'food | ##########   120.00'.
    The biggest total gets `width` '#' characters; others are proportional."""
    pass  # TODO: write your code here


def monthly_report(expenses, month):
    """Return a multi-line report: number of expenses, total, biggest expense,
    and a bar chart of spending by category for that month."""
    pass  # TODO: write your code here


# =============================================================================
# MILESTONE 5 - The interactive app
# =============================================================================
MENU = """
 1) Add an expense
 2) List all expenses
 3) Filter by category / month
 4) Monthly report
 5) Delete an expense
 6) Quit
"""


def run_app(path):
    """Menu loop. Option 6 already works - make the others work too!"""
    expenses = load_expenses(path) or []
    while True:
        print(MENU)
        try:
            choice = input("Choose 1-6: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if choice == "6":
            print("Goodbye!")
            return
        # TODO: handle choices 1-5 using the functions above.
        #       Ask for input in a loop until the validators stop raising
        #       ValueError, and call save_expenses() after every change.
        print("TODO: this menu option isn't built yet.")


# =============================================================================
# PROGRESS REPORT - run:  python starter.py --demo
# You don't need to change anything below this line.
# =============================================================================
def _raises_value_error(func, *args):
    try:
        func(*args)
    except ValueError:
        return True
    return False


def _sample_expenses():
    expenses = []
    today = date(2026, 12, 15)
    add_expense(expenses, "10", "food", "2026-12-01", "", today)
    add_expense(expenses, "30", "rent", "2026-12-02", "", today)
    add_expense(expenses, "5", "food", "2026-11-20", "", today)
    return expenses


def _milestones():
    today = date(2026, 12, 15)

    def check_parse_amount():
        return parse_amount(" $1,250.5 ") == 1250.5 and _raises_value_error(parse_amount, "abc") \
            and _raises_value_error(parse_amount, "-1") and _raises_value_error(parse_amount, "nan")

    def check_parse_date():
        return parse_date("", today) == "2026-12-15" and parse_date("2026-12-02", today) == "2026-12-02" \
            and _raises_value_error(parse_date, "2026-02-30", today) \
            and _raises_value_error(parse_date, "2027-01-01", today)

    def check_parse_month():
        return parse_month("2026-12") == "2026-12" and _raises_value_error(parse_month, "12-2026")

    def check_normalize_category():
        return normalize_category("  Eating   Out ") == "eating out" and _raises_value_error(normalize_category, " ")

    def check_storage():
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.json"
            if load_expenses(path) != []:
                return False
            records = [{"id": 1, "date": "2026-12-01", "category": "food", "amount": 9.5, "note": ""}]
            save_expenses(path, records)
            return load_expenses(path) == records

    def check_add_expense():
        expenses = []
        first = add_expense(expenses, "12.5", "Food", "2026-12-01", "lunch", today)
        second = add_expense(expenses, "3", "food", "", "", today)
        rejected = _raises_value_error(add_expense, expenses, "-1", "food", "", "", today)
        return first["id"] == 1 and second["id"] == 2 and second["date"] == "2026-12-15" \
            and first["category"] == "food" and len(expenses) == 2 and rejected

    def check_delete_expense():
        expenses = _sample_expenses()
        return delete_expense(expenses, 2)["category"] == "rent" and delete_expense(expenses, 99) is None \
            and len(expenses) == 2

    def check_filter():
        expenses = _sample_expenses()
        return [e["id"] for e in filter_expenses(expenses, category="food")] == [3, 1] \
            and [e["id"] for e in filter_expenses(expenses, month="2026-12")] == [1, 2]

    def check_totals():
        expenses = _sample_expenses()
        return total_amount(expenses) == 45 and list(totals_by_category(expenses).items()) == [("rent", 30), ("food", 15)]

    def check_formatting():
        expenses = _sample_expenses()
        table, chart, report = format_table(expenses), bar_chart({"a": 10, "b": 5}, width=10), monthly_report(expenses, "2026-12")
        return isinstance(table, str) and "TOTAL" in table and chart[0].count("#") == 10 \
            and chart[1].count("#") == 5 and isinstance(report, str) and "rent" in report

    return [
        ("parse_amount()", check_parse_amount),
        ("parse_date()", check_parse_date),
        ("parse_month()", check_parse_month),
        ("normalize_category()", check_normalize_category),
        ("load_expenses() + save_expenses()", check_storage),
        ("add_expense()", check_add_expense),
        ("delete_expense()", check_delete_expense),
        ("filter_expenses()", check_filter),
        ("total_amount() + totals_by_category()", check_totals),
        ("format_table() + bar_chart() + monthly_report()", check_formatting),
    ]


def progress_report():
    print("Expense Tracker - progress report")
    print("-" * 50)
    done = 0
    milestones = _milestones()
    for name, check in milestones:
        try:
            ok = bool(check())
        except Exception:  # stubs return None, so most checks error out until built
            ok = False
        if ok:
            done += 1
            print(f"  [done] {name}")
        else:
            print(f"  TODO:  {name}")
    print("-" * 50)
    print(f"{done}/{len(milestones)} pieces working")
    if done == len(milestones):
        print("Everything works! Now finish run_app() and try: python starter.py")
    else:
        print("Build the next TODO item (see the build plan in README.md), then run this again.")


if __name__ == "__main__":
    if "--demo" in sys.argv[1:]:
        progress_report()
    else:
        run_app(DEFAULT_FILE)
