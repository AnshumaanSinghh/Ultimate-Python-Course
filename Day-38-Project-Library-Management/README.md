# Day 38 - 🛠️ Project: Library Management System

> **Phase 4 - Object-Oriented Python** · ⏱️ ~2-3 hours · Level: 🟡 Intermediate project

[⬅️ Day 37 - Dataclasses & Enums](../Day-37-Dataclasses-and-Enums/README.md) · [🏠 Course Home](../README.md) · [Day 39 - Type Hints ➡️](../Day-39-Type-Hints/README.md)

---

## 🎯 The brief

The City Library still tracks loans on paper. Your job is to build the software
that runs it: a **catalogue** of books, **members** who borrow them, **loans** with
due dates, **late fines**, and the **rules** that stop people breaking them.

This project brings the whole OOP phase together:

| Skill | Where you'll use it |
|-------|--------------------|
| Classes & objects (Day 31) | `Library`, the heart of the system |
| Custom exceptions (Day 22) | One error class per broken rule |
| Properties (Day 36) | `Member.active_loans`, `MembershipType.borrow_limit` |
| Dataclasses & enums (Day 37) | `Book`, `Member`, `Loan`, `MembershipType` |
| Dates (Day 24) | Due dates, days overdue, fines |
| Dicts (Day 11) | Fast lookups by ISBN and member ID |

---

## 📋 Requirements

**Books**
- A book has an ISBN, title, author, year, and a number of **copies** (default 1).
- The library tracks how many copies are **available** right now.
- Adding a book whose ISBN already exists **adds copies** instead of duplicating it.
- Search finds books whose title, author or ISBN contains the query (case-insensitive).

**Members**
- A member has an ID, a name, a membership type, and the fines they owe.
- Membership types set the limits:

  | Type | Max books at once | Loan length |
  |------|:-----------------:|:-----------:|
  | Standard | 3 | 14 days |
  | Premium | 6 | 21 days |

**Borrowing rules**, checked in this order:

| # | Rule | Error |
|---|------|-------|
| 1 | The member and book must exist | `MemberNotFoundError`, `BookNotFoundError` |
| 2 | Members who owe fines can't borrow | `OutstandingFinesError` |
| 3 | Members can't exceed their borrow limit | `BorrowLimitError` |
| 4 | A member can't borrow two copies of the same book | `LoanError` |
| 5 | At least one copy must be available | `BookUnavailableError` |

**Returns and fines**
- Returning a book puts the copy back on the shelf.
- Late returns cost **$0.25 per day**, capped at **$10.00 per loan**. The fine is added to what the member owes.
- Members can pay part or all of their fines (not more than they owe).

**Reports**
- List overdue loans (oldest first).
- Print a summary: titles, copies, copies on loan, members, overdue loans and unpaid fines.

---

## 🧩 The design

```mermaid
classDiagram
    class Library {
        -dict books
        -dict members
        -list loans
        +add_book(book)
        +search(query) list
        +add_member(member)
        +borrow(member_id, isbn) Loan
        +return_book(member_id, isbn) float
        +pay_fine(member_id, amount) float
        +overdue_loans() list
        +report() str
    }
    class Book {
        +isbn
        +title
        +author
        +year
        +copies
        +available
        +matches(query) bool
    }
    class Member {
        +member_id
        +name
        +membership
        +fines_owed
        +active_loans
    }
    class Loan {
        +borrowed_on
        +due_on
        +returned_on
        +days_overdue(today) int
        +fine(today) float
        +is_overdue(today) bool
    }
    class MembershipType {
        <<enumeration>>
        STANDARD
        PREMIUM
        +borrow_limit
        +loan_days
    }
    Library "1" o-- "*" Book
    Library "1" o-- "*" Member
    Library "1" o-- "*" Loan
    Loan "*" --> "1" Book
    Loan "*" --> "1" Member
    Member --> MembershipType
```

Three design decisions are worth understanding before you start:

1. **Data classes hold data, `Library` enforces rules.** `Book`, `Member` and `Loan`
   know simple facts about themselves (am I overdue? what's my fine?). Only
   `Library` changes state across objects. Every rule lives in one place.
2. **Check everything, then change anything.** `borrow()` checks all five rules
   *before* it touches a single counter. A refused borrow leaves the library
   exactly as it was.
3. **The clock is injected.** `Library(name, today=date.today)` takes a *function*
   that returns today's date. The demo and the progress check pass a `FakeClock`
   they can move forward 20 days in an instant. This is **dependency injection**,
   and it makes date-based code testable.

---

## 🪜 Step-by-step build plan

Open [`starter.py`](starter.py). The settings, exceptions, enum, data-class
fields and the whole menu are written for you. After **each** step, run:

```bash
python starter.py --demo
```

and watch one more line change from `TODO` to `DONE`.

| Step | Build | Hints |
|------|-------|-------|
| 1 | `Book.__post_init__`, `Book.matches` | Use `ValueError` for bad input. `casefold()` ignores case better than `lower()`. `any()` over the three fields keeps it short. |
| 2 | `Member.active_loans`, `Loan.days_overdue`, `Loan.fine`, `Loan.is_overdue` | `(date_a - date_b).days` gives whole days. `max(0, ...)` stops negatives and `min(..., cap)` caps the fine. |
| 3 | `add_book`, `find_book`, `search`, `add_member`, `find_member` | Store objects in dicts keyed by ISBN and ID. Turn a `KeyError` into your own error with `raise ... from None`. |
| 4 | `borrow` | Follow the rule order in the table above. Use `timedelta(days=...)` for the due date. Record the loan on the member **and** the library. |
| 5 | `return_book`, `pay_fine`, `overdue_loans` | Look only at the member's *active* loans. Use `round(..., 2)` for money. |
| 6 | `report` | Build a list of lines and `"\n".join()` them. |

When all six steps say `DONE`, run `python starter.py` and use the real menu.

---

## ▶️ Running the reference solution

```bash
python solution.py --demo   # a scripted tour (always prints the same dates)
python solution.py          # the interactive menu
```

A slice of the demo output:

```
--- Borrowing ---
  OK      Ana borrows The Hobbit -> 2026-01-19
  REFUSED Ben borrows The Hobbit -> BookUnavailableError: all copies of 'The Hobbit' are on loan
  REFUSED Ana borrows Clean Code (4th book) -> BorrowLimitError: Ana has reached the limit of 3 books

--- 2026-01-25: 20 days later ---
  OVERDUE Ana: 'The Hobbit' was due 2026-01-19 (6 days, fine so far $1.50)
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Changing `available` *before* checking all rules | A refused borrow still removes a copy | Validate first, mutate last |
| `loans: list = []` in `Member` | Every member shares one list of loans | `field(default_factory=list)` |
| Printing a `Member` whose repr includes loans, whose repr includes the member... | `RecursionError` | `field(repr=False)` on the back-reference |
| Calling `date.today()` all over the code | Impossible to test "20 days later" | Inject a clock function |
| Comparing books by title | Two editions with the same title get mixed up | Use the ISBN (or `is`) as identity |
| `print()` inside `Library` methods | The class can't be reused in a web app or tests | Return values and raise errors. Let the menu print. |

---

## 🧠 Pro Corner: stretch goals

Pick any of these to turn the project into portfolio material:

1. **Persistence.** Save and load the library as JSON (Day 23) or SQLite (Day 47).
   Store enum `.value`s and ISO date strings, and rebuild the objects on load.
2. **A storage `Protocol`.** Define `class Repository(Protocol)` with
   `get_book`, `save_book`, ... (Day 39), then write `InMemoryRepository` and
   `SqliteRepository`. `Library` depends on the protocol, not a concrete class.
   That's the *dependency inversion* principle.
3. **Tests.** Write a `unittest` suite (Day 41) using `FakeClock`. Cover every
   rule, including the boundaries: returned exactly on the due date, and a fine at exactly the cap.
4. **Money done right.** Swap `float` for `decimal.Decimal` so `$0.10 + $0.20`
   is exactly `$0.30`.
5. **Reservations.** When all copies are out, let members join a waiting list
   (`collections.deque`). On return, hold the copy for the first person in line.
6. **Events.** Have `Library` notify observers (`on_overdue`, `on_returned`) so you
   can plug in "email" or logging behaviour without editing `Library`.
7. **Type-check it.** Add full type hints and run `mypy --strict solution.py`.

**Design questions to think about (common in interviews):**
- Why is `Loan` its own class instead of a list of ISBNs on `Member`? *(It carries
  its own data, dates and returned status, and it's the natural place for fine logic.)*
- Where should the "max 3 books" rule live: `Member`, `MembershipType` or
  `Library`? *(The **number** belongs to `MembershipType`. **Enforcing** it belongs
  to `Library`, which sees the whole picture.)*
- How would you stop two librarians lending the last copy at the same moment?
  *(Transactions or locks. See Days 44 and 47.)*

---

## ✅ Checklist

- [ ] `python starter.py --demo` shows 6/6 steps `DONE`
- [ ] I can explain why `Library` enforces the rules instead of `Book` or `Member`
- [ ] I can explain why the clock is passed in
- [ ] My `borrow()` leaves the library unchanged when it refuses
- [ ] I used the interactive menu to borrow and return a book
- [ ] (Pro) I completed at least one stretch goal

---

## 📚 Further reading

- [`dataclasses`](https://docs.python.org/3/library/dataclasses.html) and [`enum`](https://docs.python.org/3/library/enum.html)
- [`datetime`: date arithmetic with `timedelta`](https://docs.python.org/3/library/datetime.html#timedelta-objects)
- [User-defined exceptions](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions)
- [Mermaid class diagrams](https://mermaid.js.org/syntax/classDiagram.html) (GitHub renders them in Markdown)

---

[⬅️ Day 37](../Day-37-Dataclasses-and-Enums/README.md) · [🏠 Course Home](../README.md) · [Day 39 ➡️](../Day-39-Type-Hints/README.md)
