# Day 30 - 🛠️ Project: Expense Tracker

> **Phase 3 - Files, Errors & the Standard Library** · ⏱️ ~2-3 hours · Level: 🟡 Intermediate

[⬅️ Day 29 - Context Managers](../Day-29-Context-Managers/README.md) · [🏠 Course Home](../README.md) · [Day 31 - Classes & Objects ➡️](../Day-31-Classes-and-Objects/README.md)

---

## 🎯 What you'll build

A command-line **expense tracker** that remembers your spending between runs:

```
Report for 2026-12
==================
Expenses:        6
Total spent:     1,352.15
Average per day: 225.36  (over 6 day(s) with spending)
Biggest expense: 1,200.00 on rent (2026-12-01)

Spending by category:
  rent      | ##############################   1,200.00
  fun       | ##                                  60.00
  transport | ##                                  60.00
  food      | #                                   32.15
```

It brings together everything from Phase 3:

| Skill | Where it's used | Learned on |
|-------|-----------------|------------|
| Functions & arguments | Every feature is a small function | Days 14-15 |
| Lists, dicts, comprehensions | Expenses are a list of dicts | Days 9-13 |
| Lambdas & `sorted(key=...)` | Sorting by date, ranking categories | Day 17 |
| Files & `pathlib` | Reading and writing the data file | Day 21 |
| Exceptions (incl. custom ones) | Validating input, handling broken files | Day 22 |
| JSON & CSV | Saving data, exporting to a spreadsheet | Day 23 |
| `datetime` | Parsing and validating dates | Day 24 |
| `with` / context managers | Safe file handling, temp folders | Day 29 |

---

## 📋 Requirements

**Must have**

1. **Add** an expense: amount, category, date (blank = today) and an optional note.
2. **List** all expenses in a neat table with a total.
3. **Filter** by category and/or month (`YYYY-MM`).
4. **Monthly report**: count, total, average per day, biggest expense, and an ASCII bar chart per category.
5. **Delete** an expense by its id.
6. **Save automatically** to a JSON file after every change, and load it on start-up.
7. **Never crash on bad input.** Re-ask with a helpful message instead.

**Validation rules**

| Field | Rule |
|-------|------|
| amount | A number > 0 and ≤ 1,000,000. Accept `12.5`, `$12.50` and `1,250`. Reject `abc`, `-5`, `nan` and `inf`. Round to 2 decimals. |
| category | Required. Trim it, lower-case it and squeeze inner spaces (`" Eating  Out "` becomes `"eating out"`). Max 20 characters. |
| date | `YYYY-MM-DD`, must be a real date (no 2026-02-30) and not in the future. Blank means today. |
| note | Optional. Trim it and cut it to 60 characters. |

---

## 💾 Data format

`expenses.json` holds a version number plus a list of expense objects:

```json
{
  "version": 1,
  "expenses": [
    {"id": 1, "date": "2026-11-28", "category": "food", "amount": 12.5, "note": "lunch with team"},
    {"id": 2, "date": "2026-12-01", "category": "rent", "amount": 1200.0, "note": "December rent"}
  ]
}
```

Why these choices?

- **ISO dates (`YYYY-MM-DD`) sort correctly as plain text**, and `date.startswith("2026-12")` filters a month.
- **A `version` field** lets a future version of your program recognise and upgrade old files.
- **ids never get reused**: the next id is the biggest id plus 1, so deleting #3 doesn't make a new expense take its number.

---

## 🧱 Build plan (work in `starter.py`)

Run `python starter.py --demo` after each milestone. It reports which pieces already work.

### Milestone 1: Validation
Write `parse_amount`, `parse_date`, `parse_month` and `normalize_category`.
Each returns a clean value **or raises `ValueError("friendly message")`**.
Test them in the REPL: `python -i starter.py`, then `parse_amount("$1,250")`.

### Milestone 2: Storage
`load_expenses(path)` returns `[]` if the file doesn't exist and raises
`DataFileError` if the JSON is broken. `save_expenses(path, expenses)` writes the
JSON with `indent=2` so it's readable.

### Milestone 3: Core logic
`add_expense` **validates everything first, then appends**, so a bad date never
leaves half an expense behind. Then write `delete_expense`, `filter_expenses`,
`total_amount` and `totals_by_category`.

### Milestone 4: Formatting
`format_table`, `bar_chart` and `monthly_report` **return strings** instead of printing.
Use f-string alignment: `f"{name:<12}"`, `f"{amount:>10,.2f}"`.

### Milestone 5: The interactive app
Finish `run_app`: show the menu, read a choice, call your functions, save after
every change, and handle `EOFError` / `KeyboardInterrupt` so Ctrl+C exits cleanly.

---

## 💡 Hints

<details>
<summary>How do I keep asking until the input is valid?</summary>

```python
def ask(prompt, parser):
    while True:
        try:
            return parser(input(prompt))
        except ValueError as error:
            print(f"  ! {error}")
```
`ask("Amount: ", parse_amount)` now loops until the amount is valid.
</details>

<details>
<summary>How do I calculate the next id?</summary>

```python
next_id = max((e["id"] for e in expenses), default=0) + 1
```
`default=0` handles the empty list.
</details>

<details>
<summary>How do I total by category?</summary>

```python
totals = {}
for e in expenses:
    totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
```
Then sort the pairs: `sorted(totals.items(), key=lambda pair: pair[1], reverse=True)`.
</details>

<details>
<summary>How long should each bar be?</summary>

`length = round(value / biggest * width)`. The biggest category gets `width`
`#` characters and the others are proportional. Use `max(1, ...)` so tiny
categories still show at least one `#`.
</details>

---

## ▶️ Running the reference solution

```bash
python solution.py --demo          # scripted tour of every feature (no typing needed)
python solution.py                 # the real app - creates expenses.json in this folder
python solution.py --file my.json  # use another data file
```

> ⚠️ `expenses.json` holds *your* data. Don't commit it to Git if the numbers are real.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| `float(input())` with no `try` | One typo crashes the whole app | Wrap parsing in `try/except ValueError` and re-ask |
| Forgetting `float("nan")` is valid | `nan` poisons every total (`nan + 5 == nan`) | Check `math.isfinite(amount)` |
| `open(path)` without `encoding="utf-8"` | Notes with accents break on Windows | Always pass `encoding="utf-8"` |
| `print()` inside core functions | Can't reuse or test them | Return values; print only in the UI layer |
| Overwriting the data file directly | A crash mid-write corrupts all data | Write to a temp file, then `os.replace()` |
| Catching `except Exception:` everywhere | Real bugs get hidden | Catch the specific errors you expect |
| Missing `newline=""` for CSV | Blank lines between rows on Windows | `open(path, "w", newline="", encoding="utf-8")` |

---

## 🧠 Pro Corner

**Layered design.** `solution.py` is split into *validation → storage → core
logic → formatting → UI*. Only the UI layer calls `input()` or `print()`. That
means you could put a web or GUI front end on the same core without changing
it, and every core function can be unit tested in a line or two (Day 41).

**Money and floats.** `0.1 + 0.2 == 0.30000000000000004`. Rounding to 2 decimals
hides this for a personal tool, but financial software uses either:
- `decimal.Decimal("12.50")` (exact decimal arithmetic, stored in JSON as a string), or
- **integer cents** (`1250`), where you only format as `12.50` on output.

**Atomic writes.** `save_expenses` writes `expenses.json.tmp` and then calls
`os.replace(tmp, real)`. A rename on the same filesystem is atomic, so readers
see either the old file or the new one, never a half-written mix.

**Dependency injection for time.** `parse_date(text, today=None)` lets tests and
the demo pass a fixed date. Code that calls `date.today()` deep inside is hard to
test. Code that *accepts* the current time as a parameter is easy to test.

**Schema versioning.** Storing `"version": 1` costs nothing today and saves you
later. When you add, say, a `currency` field, `load_expenses` can see
`version == 1` and upgrade old records on the fly.

**Validate at the boundary, trust inside.** Data is validated when it *enters*
the program (user input, file load). Core functions can then assume clean data.
This keeps them simple and fast.

---

## 🚀 Stretch goals

| Level | Idea |
|-------|------|
| 🟢 | Add an "edit expense" option |
| 🟢 | Show a report of the top 3 biggest expenses of all time |
| 🟡 | Monthly **budgets** per category, with a warning when you go over |
| 🟡 | **Recurring** expenses (rent every month) that are added automatically |
| 🟡 | Store money as integer cents or `Decimal` instead of floats |
| 🔴 | After Day 37: refactor into an `Expense` **dataclass** and an `ExpenseBook` class |
| 🔴 | After Day 41: write unit tests for every core function |
| 🔴 | After Day 47: swap JSON storage for **SQLite** without changing the core logic |
| 🔴 | After Day 48: replace the menu with an `argparse` CLI (`tracker add 12.5 food`) |

---

## ✅ Checklist

- [ ] `python starter.py --demo` shows all 10 pieces as `[done]`
- [ ] My app never crashes on bad input (try letters, negatives, `nan`, empty lines)
- [ ] Data survives closing and re-opening the app
- [ ] The monthly report shows a bar chart
- [ ] My core functions don't call `input()` or `print()`
- [ ] (Pro) I implemented at least one 🔴 stretch goal

---

## 📚 Further reading

- [`json` module](https://docs.python.org/3/library/json.html)
- [`csv` module](https://docs.python.org/3/library/csv.html)
- [`datetime.strptime` format codes](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes)
- [`os.replace`](https://docs.python.org/3/library/os.html#os.replace)
- [`decimal` - exact decimal arithmetic](https://docs.python.org/3/library/decimal.html)

---

[⬅️ Day 29](../Day-29-Context-Managers/README.md) · [🏠 Course Home](../README.md) · [Day 31 ➡️](../Day-31-Classes-and-Objects/README.md)
