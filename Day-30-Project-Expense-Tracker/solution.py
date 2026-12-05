"""
Day 30 - Project: Expense Tracker (reference solution)
=====================================================

A command-line expense tracker built ONLY with skills from Days 1-29:
functions, lists, dicts, f-strings, files, JSON, CSV, exceptions and datetime.
No classes yet - that's on purpose. (Refactoring this into classes is a great
exercise after Day 37!)

How to run
----------
    python solution.py                  # interactive app, saves to expenses.json
    python solution.py --file my.json   # use a different data file
    python solution.py --demo           # scripted demo (uses a temporary file)

How the code is organised
-------------------------
    1. Settings (constants)
    2. Validation   - turn messy user text into clean values (or raise ValueError)
    3. Storage      - load/save the JSON file, export CSV
    4. Core logic   - add, delete, filter, summarise (pure functions: no input/print)
    5. Formatting   - turn data into nice text tables, reports and bar charts
    6. Interactive app (menu loop)
    7. Demo + entry point

PRO TIP: Keeping "core logic" free of input() and print() is the single most
useful design habit in this file. Pure functions are easy to test (Day 41),
easy to reuse from a web app or GUI, and easy to reason about.
"""

import csv
import json
import math
import os
import sys
import tempfile
from datetime import date, datetime
from pathlib import Path

# =============================================================================
# 1. SETTINGS
# =============================================================================
# NOTE: UPPER_CASE names are constants by convention - values we don't change
#       while the program runs. Putting them at the top makes them easy to tweak.
DEFAULT_FILE = "expenses.json"
DATA_VERSION = 1             # bump this if the file format ever changes
MAX_AMOUNT = 1_000_000       # underscores make big numbers readable (Day 2)
MAX_CATEGORY_LENGTH = 20
MAX_NOTE_LENGTH = 60
DATE_FORMAT = "%Y-%m-%d"     # ISO 8601, e.g. 2026-12-02 - sorts correctly as text!
MONTH_FORMAT = "%Y-%m"       # e.g. 2026-12
REQUIRED_KEYS = {"id", "date", "category", "amount", "note"}


class DataFileError(Exception):
    """Raised when the data file exists but can't be understood.

    NOTE: A custom exception (Day 22) lets callers catch *our* problem
    specifically, without accidentally hiding unrelated bugs.
    """


# =============================================================================
# 2. VALIDATION - every function either returns a clean value or raises
#    ValueError with a message that's friendly enough to show the user.
# =============================================================================
def parse_amount(text):
    """Turn user text like ' $1,250.5 ' into a float rounded to 2 decimals.

    >>> parse_amount("$1,250.5")
    1250.5
    """
    cleaned = str(text).strip().replace(",", "").lstrip("$")
    try:
        amount = float(cleaned)
    except ValueError:
        # "from None" hides the original, less friendly error from the traceback.
        raise ValueError(f"'{text}' is not a number - try something like 12.50") from None

    # GOTCHA: float("nan") and float("inf") parse without error! math.isfinite
    #         rejects both, so they can't sneak into our totals.
    if not math.isfinite(amount):
        raise ValueError("amount must be a normal number")
    if amount <= 0:
        raise ValueError("amount must be greater than 0")
    if amount > MAX_AMOUNT:
        raise ValueError(f"amount must be at most {MAX_AMOUNT:,}")
    # PRO TIP: floats can't store most decimals exactly (0.1 + 0.2 != 0.3).
    #          Rounding to cents is fine for a personal tracker; for real money
    #          use decimal.Decimal or store whole cents as int (see README).
    return round(amount, 2)


def parse_date(text, today=None):
    """Turn 'YYYY-MM-DD' (or '' / 'today') into an ISO date string.

    `today` can be passed in so tests and the demo always get the same answer.
    PRO TIP: this is "dependency injection" in its simplest form - instead of
    the function secretly calling date.today(), the caller may supply it.
    """
    today = today or date.today()
    cleaned = str(text).strip().lower()
    if cleaned in ("", "today"):
        return today.isoformat()
    try:
        # strptime = "string parse time". It also rejects impossible dates
        # such as 2026-02-30, which a simple pattern check would miss.
        parsed = datetime.strptime(cleaned, DATE_FORMAT).date()
    except ValueError:
        raise ValueError(f"'{text}' is not a valid date - use YYYY-MM-DD, e.g. 2026-12-02") from None
    if parsed > today:
        raise ValueError("date can't be in the future")
    return parsed.isoformat()


def parse_month(text):
    """Validate a month like '2026-12' and return it in canonical form."""
    cleaned = str(text).strip()
    try:
        return datetime.strptime(cleaned, MONTH_FORMAT).strftime(MONTH_FORMAT)
    except ValueError:
        raise ValueError(f"'{text}' is not a valid month - use YYYY-MM, e.g. 2026-12") from None


def normalize_category(text):
    """Clean up a category name: trimmed, lower-case, letters/digits/spaces/-."""
    # " ".join(text.split()) also squeezes repeated inner spaces: "eating   out"
    name = " ".join(str(text).split()).lower()
    if not name:
        raise ValueError("category can't be empty")
    if len(name) > MAX_CATEGORY_LENGTH:
        raise ValueError(f"category must be at most {MAX_CATEGORY_LENGTH} characters")
    if not all(char.isalnum() or char in " -" for char in name):
        raise ValueError("category may only contain letters, digits, spaces and '-'")
    return name


def clean_note(text):
    """Trim a note and cut it to a sensible length (notes are optional)."""
    note = " ".join(str(text).split())
    return note[:MAX_NOTE_LENGTH]


def validate_record(record):
    """Check that a dict loaded from disk looks like an expense. Raise ValueError if not."""
    if not isinstance(record, dict):
        raise ValueError("each expense must be a JSON object")
    missing = REQUIRED_KEYS - record.keys()     # set difference (Day 12)
    if missing:
        raise ValueError(f"missing keys: {', '.join(sorted(missing))}")
    if not isinstance(record["id"], int) or record["id"] < 1:
        raise ValueError("id must be a positive whole number")
    # Re-use the same validators as user input, so the rules live in ONE place.
    parse_amount(record["amount"])
    datetime.strptime(record["date"], DATE_FORMAT)
    normalize_category(record["category"])


# =============================================================================
# 3. STORAGE
# =============================================================================
def load_expenses(path):
    """Load the list of expenses from a JSON file.

    - Missing file -> empty list (first run).
    - Broken file  -> DataFileError with a helpful message (we never silently
      throw the user's data away).
    """
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as error:
        raise DataFileError(
            f"{path} is not valid JSON (line {error.lineno}, column {error.colno}). "
            "Fix it by hand or move it away to start fresh."
        ) from error

    if not isinstance(data, dict) or not isinstance(data.get("expenses"), list):
        raise DataFileError(f"{path} doesn't look like an expense file")
    for position, record in enumerate(data["expenses"], start=1):
        try:
            validate_record(record)
        except ValueError as error:
            raise DataFileError(f"expense #{position} in {path} is invalid: {error}") from error
    return data["expenses"]


def save_expenses(path, expenses):
    """Save expenses to JSON *atomically* and return the path written.

    PRO TIP: We write to a temporary file first, then os.replace() it over the
    real file. os.replace is atomic on the same disk, so a crash or power cut
    halfway through can never leave a half-written, corrupted data file.
    """
    path = Path(path)
    temp_path = path.with_name(path.name + ".tmp")
    payload = {"version": DATA_VERSION, "expenses": expenses}
    with open(temp_path, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2)
    os.replace(temp_path, path)
    return path


def export_csv(expenses, path):
    """Write expenses to a CSV file that opens in Excel/Sheets. Returns row count."""
    fieldnames = ["id", "date", "category", "amount", "note"]
    # GOTCHA: newline="" is required by the csv module, otherwise Windows gets
    #         blank lines between rows.
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for expense in sort_expenses(expenses):
            # Write amounts with exactly 2 decimals (12.50, not 12.5).
            writer.writerow({**expense, "amount": f"{expense['amount']:.2f}"})
    return len(expenses)


# =============================================================================
# 4. CORE LOGIC - pure functions: data in, data out. No input(), no print().
# =============================================================================
def next_id(expenses):
    """Return the next free id: one more than the biggest id so far."""
    # max(..., default=0) handles the empty list without an if statement.
    return max((expense["id"] for expense in expenses), default=0) + 1


def add_expense(expenses, amount, category, date_text="", note="", today=None):
    """Validate the inputs, append a new expense dict, and return it.

    Raises ValueError (from the validators) if anything is invalid, and in
    that case the list is NOT modified.
    """
    # Validate EVERYTHING first, then change data - so a bad date can't leave
    # a half-added expense behind.
    record = {
        "id": next_id(expenses),
        "date": parse_date(date_text, today),
        "category": normalize_category(category),
        "amount": parse_amount(amount),
        "note": clean_note(note),
    }
    expenses.append(record)
    return record


def delete_expense(expenses, expense_id):
    """Remove the expense with this id. Return the removed dict, or None."""
    for index, expense in enumerate(expenses):
        if expense["id"] == expense_id:
            return expenses.pop(index)
    return None


def sort_expenses(expenses):
    """Return a NEW list sorted by date, then id (oldest first)."""
    return sorted(expenses, key=lambda expense: (expense["date"], expense["id"]))


def filter_expenses(expenses, category=None, month=None):
    """Return expenses matching an optional category and/or month ('YYYY-MM')."""
    if category is not None:
        category = normalize_category(category)
    if month is not None:
        month = parse_month(month)
    return [
        expense
        for expense in sort_expenses(expenses)
        if (category is None or expense["category"] == category)
        # ISO dates start with YYYY-MM, so a prefix check is enough.
        and (month is None or expense["date"].startswith(month))
    ]


def total_amount(expenses):
    """Sum of all amounts, rounded to cents."""
    return round(sum(expense["amount"] for expense in expenses), 2)


def totals_by_category(expenses):
    """Return {category: total}, biggest spending first."""
    totals = {}
    for expense in expenses:
        # dict.get(key, 0) avoids a KeyError the first time we see a category.
        totals[expense["category"]] = totals.get(expense["category"], 0) + expense["amount"]
    # PRO TIP: dicts keep insertion order (3.7+), so building a new dict from
    #          sorted pairs gives us a "sorted dict" for free.
    ordered = sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))
    return {category: round(total, 2) for category, total in ordered}


def months_with_data(expenses):
    """Sorted list of distinct 'YYYY-MM' strings that have expenses."""
    return sorted({expense["date"][:7] for expense in expenses})


# =============================================================================
# 5. FORMATTING - turn data into text. Still no print(): we RETURN strings.
# =============================================================================
def format_table(expenses):
    """Return a fixed-width text table of expenses."""
    if not expenses:
        return "(no expenses)"
    header = f"{'ID':>4}  {'Date':<10}  {'Category':<{MAX_CATEGORY_LENGTH}}  {'Amount':>10}  Note"
    lines = [header, "-" * len(header)]
    for expense in sort_expenses(expenses):
        lines.append(
            f"{expense['id']:>4}  {expense['date']:<10}  "
            f"{expense['category']:<{MAX_CATEGORY_LENGTH}}  "
            f"{expense['amount']:>10,.2f}  {expense['note']}"
        )
    lines.append("-" * len(header))
    lines.append(f"{'TOTAL':<{4 + 2 + 10 + 2 + MAX_CATEGORY_LENGTH}}  {total_amount(expenses):>10,.2f}")
    return "\n".join(lines)


def bar_chart(totals, width=30):
    """Return lines like 'food      | ##########            120.00'.

    Each bar's length is proportional to the biggest total.
    """
    if not totals:
        return ["(nothing to chart)"]
    biggest = max(totals.values())
    label_width = max(len(name) for name in totals)
    lines = []
    for name, value in totals.items():
        # round() + max(1, ...) so even tiny categories get a visible bar.
        length = max(1, round(value / biggest * width)) if biggest else 0
        lines.append(f"{name:<{label_width}} | {'#' * length:<{width}} {value:>10,.2f}")
    return lines


def monthly_report(expenses, month):
    """Return a multi-line report for one month."""
    month = parse_month(month)
    selected = filter_expenses(expenses, month=month)
    title = f"Report for {month}"
    lines = [title, "=" * len(title)]
    if not selected:
        lines.append("No expenses recorded this month.")
        return "\n".join(lines)

    total = total_amount(selected)
    days_with_spending = len({expense["date"] for expense in selected})
    biggest = max(selected, key=lambda expense: expense["amount"])
    lines += [
        f"Expenses:        {len(selected)}",
        f"Total spent:     {total:,.2f}",
        f"Average per day: {total / days_with_spending:,.2f}  (over {days_with_spending} day(s) with spending)",
        f"Biggest expense: {biggest['amount']:,.2f} on {biggest['category']} ({biggest['date']})",
        "",
        "Spending by category:",
    ]
    lines += ["  " + line for line in bar_chart(totals_by_category(selected))]
    return "\n".join(lines)


# =============================================================================
# 6. INTERACTIVE APP
# =============================================================================
MENU = """
==============================
       EXPENSE TRACKER
==============================
 1) Add an expense
 2) List all expenses
 3) Filter by category / month
 4) Monthly report
 5) Delete an expense
 6) Export to CSV
 7) Quit
"""


def ask(prompt, parser=None, allow_blank=False):
    """Keep asking until `parser(answer)` succeeds. Return the parsed value.

    Returns None if the user just presses Enter (when allow_blank=True).
    Raises EOFError if input ends (Ctrl+D / Ctrl+Z) - the caller quits nicely.
    """
    while True:
        answer = input(prompt).strip()
        if allow_blank and answer == "":
            return None
        if parser is None:
            return answer
        try:
            return parser(answer)
        except ValueError as error:
            print(f"  ! {error}")


def run_app(path):
    """The menu loop. All the real work is delegated to the functions above."""
    try:
        expenses = load_expenses(path)
    except DataFileError as error:
        print(f"Can't start: {error}")
        return
    print(f"Loaded {len(expenses)} expense(s) from {path}")

    while True:
        print(MENU)
        try:
            choice = input("Choose 1-7: ").strip()
            if choice == "1":
                amount = ask("Amount: ", parse_amount)
                category = ask("Category (e.g. food, rent): ", normalize_category)
                date_text = ask("Date YYYY-MM-DD (Enter = today): ", parse_date, allow_blank=True)
                note = ask("Note (optional): ")
                record = add_expense(expenses, amount, category, date_text or "", note)
                save_expenses(path, expenses)
                print(f"  Saved expense #{record['id']}.")
            elif choice == "2":
                print(format_table(expenses))
            elif choice == "3":
                category = ask("Category (Enter = any): ", normalize_category, allow_blank=True)
                month = ask("Month YYYY-MM (Enter = any): ", parse_month, allow_blank=True)
                print(format_table(filter_expenses(expenses, category, month)))
            elif choice == "4":
                known = ", ".join(months_with_data(expenses)) or "none yet"
                month = ask(f"Month YYYY-MM (months with data: {known}): ", parse_month)
                print(monthly_report(expenses, month))
            elif choice == "5":
                expense_id = ask("ID to delete: ", int)
                removed = delete_expense(expenses, expense_id)
                if removed:
                    save_expenses(path, expenses)
                    print(f"  Deleted #{expense_id} ({removed['category']}, {removed['amount']:.2f}).")
                else:
                    print(f"  No expense with id {expense_id}.")
            elif choice == "6":
                target = ask("CSV file name (Enter = expenses.csv): ", allow_blank=True) or "expenses.csv"
                count = export_csv(expenses, target)
                print(f"  Exported {count} row(s) to {target}.")
            elif choice == "7":
                print("Goodbye - your data is saved.")
                return
            else:
                print("  Please type a number from 1 to 7.")
        except (EOFError, KeyboardInterrupt):
            # Ctrl+D / Ctrl+Z+Enter / Ctrl+C: leave politely instead of a traceback.
            print("\nGoodbye - your data is saved.")
            return
        except OSError as error:
            # Disk full, permission denied, etc. Report it and keep the app alive.
            print(f"  File error: {error}")


# =============================================================================
# 7. DEMO + ENTRY POINT
# =============================================================================
def demo():
    """A scripted tour of every feature. Uses a temporary folder, so nothing
    is left behind in the repo."""
    print("Expense Tracker - scripted demo")
    print("=" * 60)
    today = date(2026, 12, 15)   # fixed "today" so the demo output never changes

    with tempfile.TemporaryDirectory() as folder:
        data_file = Path(folder) / "expenses.json"

        print("\n1) First run: the data file doesn't exist yet")
        expenses = load_expenses(data_file)
        print(f"   load_expenses() returned {expenses!r}")

        print("\n2) Adding expenses (messy input on purpose - it gets cleaned)")
        samples = [
            ("12.50", "Food", "2026-11-28", "lunch with team"),
            ("$1,200", "Rent", "2026-12-01", "December rent"),
            ("45", "  Transport ", "2026-12-02", "monthly bus pass"),
            ("8.75", "food", "2026-12-03", "coffee & bagel"),
            ("60", "Fun", "2026-12-06", "concert ticket"),
            ("23.40", "FOOD", "2026-12-10", "groceries"),
            ("15", "transport", "today", "taxi"),
        ]
        for amount, category, when, note in samples:
            record = add_expense(expenses, amount, category, when, note, today=today)
            print(f"   added #{record['id']}: {record['amount']:>8.2f}  {record['category']:<10} {record['date']}")

        print("\n3) Saving and loading again (round trip)")
        save_expenses(data_file, expenses)
        reloaded = load_expenses(data_file)
        print(f"   saved {len(expenses)} expenses, reloaded {len(reloaded)} -> identical: {reloaded == expenses}")

        print("\n4) All expenses")
        print(format_table(expenses))

        print("\n5) Filter: category 'food' in 2026-12")
        print(format_table(filter_expenses(expenses, category="food", month="2026-12")))

        print("\n6) Monthly report")
        print(monthly_report(expenses, "2026-12"))

        print("\n7) Validation catches bad input")
        bad_inputs = [
            (parse_amount, "abc"),
            (parse_amount, "-5"),
            (parse_amount, "nan"),
            (parse_amount, "5000000"),
            (parse_date, "2026-02-30"),
            (parse_month, "12-2026"),
            (normalize_category, "   "),
            (normalize_category, "food!!"),
        ]
        for parser, text in bad_inputs:
            try:
                parser(text)
            except ValueError as error:
                call = f"{parser.__name__}({text!r})"
                print(f"   {call:<32} -> {error}")

        print("\n8) Deleting expense #4")
        removed = delete_expense(expenses, 4)
        print(f"   removed: {removed['category']} {removed['amount']:.2f}; delete again -> {delete_expense(expenses, 4)}")

        print("\n9) Exporting to CSV")
        csv_file = Path(folder) / "expenses.csv"
        rows = export_csv(expenses, csv_file)
        first_lines = csv_file.read_text(encoding="utf-8").splitlines()[:3]
        print(f"   wrote {rows} rows; first lines:")
        for line in first_lines:
            print(f"     {line}")

        print("\n10) A corrupted data file gives a clear error, not a crash")
        data_file.write_text("{ this is not json", encoding="utf-8")
        try:
            load_expenses(data_file)
        except DataFileError as error:
            # (We shorten the temp-folder path so the demo output is the same on every computer.)
            print(f"   DataFileError: {str(error).replace(str(data_file), data_file.name)}")

    print("\nDemo finished - the temporary folder has been deleted.")


def main(argv=None):
    """Tiny argument handling with sys.argv (argparse comes on Day 48)."""
    argv = sys.argv[1:] if argv is None else argv
    if "--demo" in argv:
        demo()
        return 0
    path = DEFAULT_FILE
    if "--file" in argv:
        position = argv.index("--file")
        if position + 1 >= len(argv):
            print("Usage: python solution.py [--demo] [--file PATH]")
            return 2
        path = argv[position + 1]
    run_app(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
