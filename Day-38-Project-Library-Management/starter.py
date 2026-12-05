"""
Day 38 - Project: Library Management System (STARTER)
=====================================================

Build the library here! The README walks you through it step by step.

Usage
-----
    python starter.py --demo   # PROGRESS CHECK: shows which parts you've built
    python starter.py          # the interactive menu (works once you're done)

What's already done for you
---------------------------
- The settings, the exception classes and the MembershipType enum
- The FIELDS of Book, Member and Loan
- The whole interactive menu (the user interface isn't today's focus)

What YOU build (search for "TODO")
----------------------------------
- Book.__post_init__, Book.matches
- Member.active_loans
- Loan.days_overdue, Loan.fine, Loan.is_overdue
- Library: add_book, find_book, search, add_member, find_member,
           borrow, return_book, pay_fine, overdue_loans, report

Run `python starter.py --demo` after each step. Every "TODO" line it prints
should turn into "DONE". Stuck? solution.py has a complete, commented version.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from enum import Enum

# =============================================================================
# 1. SETTINGS (done)
# =============================================================================
FINE_PER_DAY = 0.25          # dollars per day late
MAX_FINE_PER_LOAN = 10.00    # cap for one loan's fine


# =============================================================================
# 2. EXCEPTIONS (done)
# =============================================================================
class LibraryError(Exception):
    """Base class for every error raised by the library."""


class BookNotFoundError(LibraryError):
    """No book with that ISBN exists in the catalogue."""


class MemberNotFoundError(LibraryError):
    """No member with that ID is registered."""


class BookUnavailableError(LibraryError):
    """Every copy of the book is currently on loan."""


class BorrowLimitError(LibraryError):
    """The member already has as many books as their membership allows."""


class OutstandingFinesError(LibraryError):
    """The member must pay their fines before borrowing again."""


class LoanError(LibraryError):
    """A loan-related problem (already borrowed, not borrowed, ...)."""


# =============================================================================
# 3. MEMBERSHIP TYPES (done)
# =============================================================================
class MembershipType(Enum):
    STANDARD = "standard"
    PREMIUM = "premium"

    @property
    def borrow_limit(self) -> int:
        return {MembershipType.STANDARD: 3, MembershipType.PREMIUM: 6}[self]

    @property
    def loan_days(self) -> int:
        return {MembershipType.STANDARD: 14, MembershipType.PREMIUM: 21}[self]


# =============================================================================
# 4. THE DATA CLASSES (fields done - methods are yours)
# =============================================================================
@dataclass
class Book:
    isbn: str
    title: str
    author: str
    year: int
    copies: int = 1
    available: int = field(init=False)

    def __post_init__(self) -> None:
        # TODO (Step 1): raise ValueError if copies < 1,
        #                then set self.available to self.copies.
        #                (Delete the raise line below when you start.)
        raise NotImplementedError("Book.__post_init__")

    def matches(self, query: str) -> bool:
        # TODO (Step 1): return True if `query` appears in the title, author or
        #                isbn, ignoring upper/lower case.
        raise NotImplementedError("Book.matches")

    def __str__(self) -> str:
        return f"{self.title} by {self.author} ({self.year}) [{self.available}/{self.copies} available]"


@dataclass
class Member:
    member_id: str
    name: str
    membership: MembershipType = MembershipType.STANDARD
    fines_owed: float = 0.0
    loans: list[Loan] = field(default_factory=list, repr=False)

    @property
    def active_loans(self) -> list[Loan]:
        # TODO (Step 2): return the loans whose returned_on is None.
        raise NotImplementedError("Member.active_loans")

    def __str__(self) -> str:
        return (
            f"{self.member_id} {self.name} ({self.membership.value}) - "
            f"{len(self.active_loans)}/{self.membership.borrow_limit} books, "
            f"fines ${self.fines_owed:.2f}"
        )


@dataclass
class Loan:
    book: Book
    member: Member
    borrowed_on: date
    due_on: date
    returned_on: date | None = None

    def days_overdue(self, today: date) -> int:
        # TODO (Step 2): whole days between due_on and the end date, never negative.
        #                The end date is returned_on if the book is back, else today.
        raise NotImplementedError("Loan.days_overdue")

    def fine(self, today: date) -> float:
        # TODO (Step 2): days_overdue * FINE_PER_DAY, but at most MAX_FINE_PER_LOAN.
        raise NotImplementedError("Loan.fine")

    def is_overdue(self, today: date) -> bool:
        # TODO (Step 2): True if not returned yet AND today is after due_on.
        raise NotImplementedError("Loan.is_overdue")


# =============================================================================
# 5. THE LIBRARY (yours to build)
# =============================================================================
class Library:
    def __init__(self, name: str, today=date.today) -> None:
        self.name = name
        self._today = today                     # a function returning "today"
        self._books: dict[str, Book] = {}       # isbn -> Book
        self._members: dict[str, Member] = {}   # member_id -> Member
        self._loans: list[Loan] = []            # every loan ever made

    def today(self) -> date:
        return self._today()

    # ---- catalogue -----------------------------------------------------------
    def add_book(self, book: Book) -> Book:
        # TODO (Step 3): store the book by ISBN. If the ISBN already exists,
        #                add book.copies to the existing book's copies AND available.
        #                Return the stored Book.
        raise NotImplementedError("Library.add_book")

    def find_book(self, isbn: str) -> Book:
        # TODO (Step 3): return the book, or raise BookNotFoundError.
        raise NotImplementedError("Library.find_book")

    def search(self, query: str) -> list[Book]:
        # TODO (Step 3): books whose matches(query) is True, sorted by title.
        raise NotImplementedError("Library.search")

    @property
    def books(self) -> list[Book]:
        return sorted(self._books.values(), key=lambda b: b.title)

    # ---- members -------------------------------------------------------------
    def add_member(self, member: Member) -> Member:
        # TODO (Step 3): store the member by ID. Raise LibraryError if the ID is taken.
        raise NotImplementedError("Library.add_member")

    def find_member(self, member_id: str) -> Member:
        # TODO (Step 3): return the member, or raise MemberNotFoundError.
        raise NotImplementedError("Library.find_member")

    @property
    def members(self) -> list[Member]:
        return sorted(self._members.values(), key=lambda m: m.member_id)

    # ---- loans ---------------------------------------------------------------
    def borrow(self, member_id: str, isbn: str) -> Loan:
        # TODO (Step 4): find the member and book, then check the rules IN THIS ORDER,
        #   raising the matching error:
        #     fines_owed > 0                              -> OutstandingFinesError
        #     active loans >= membership.borrow_limit     -> BorrowLimitError
        #     member already has this book                -> LoanError
        #     book.available == 0                         -> BookUnavailableError
        #   Then create a Loan due in membership.loan_days days, decrease
        #   book.available, and record the loan on the member AND the library.
        raise NotImplementedError("Library.borrow")

    def return_book(self, member_id: str, isbn: str) -> float:
        # TODO (Step 5): find the member's ACTIVE loan for this book (LoanError if
        #   none), set returned_on to today, put the copy back (available += 1),
        #   add the loan's fine to member.fines_owed, and return the fine.
        raise NotImplementedError("Library.return_book")

    def pay_fine(self, member_id: str, amount: float) -> float:
        # TODO (Step 5): ValueError if amount <= 0 or more than is owed.
        #   Subtract it and return what is still owed.
        raise NotImplementedError("Library.pay_fine")

    def overdue_loans(self) -> list[Loan]:
        # TODO (Step 5): all loans where is_overdue(today) is True, oldest due date first.
        raise NotImplementedError("Library.overdue_loans")

    def report(self) -> str:
        # TODO (Step 6): return a multi-line summary: titles, copies, copies on
        #   loan, members, overdue loans and total unpaid fines.
        raise NotImplementedError("Library.report")


# =============================================================================
# 6. THE INTERACTIVE MENU (done)
# =============================================================================
def seed(library: Library) -> None:
    for book in (
        Book("978-0141439518", "Pride and Prejudice", "Jane Austen", 1813),
        Book("978-0451524935", "1984", "George Orwell", 1949, copies=2),
        Book("978-0547928227", "The Hobbit", "J.R.R. Tolkien", 1937),
        Book("978-0441172719", "Dune", "Frank Herbert", 1965),
        Book("978-0132350884", "Clean Code", "Robert C. Martin", 2008),
    ):
        library.add_book(book)
    library.add_member(Member("M001", "Ana"))
    library.add_member(Member("M002", "Ben", MembershipType.PREMIUM))


MENU = """
===== Library menu =====
 1. List books        6. Return a book
 2. Search books      7. Overdue loans
 3. Add a book        8. Pay a fine
 4. List members      9. Report
 5. Borrow a book     0. Quit
"""


def ask(prompt: str) -> str:
    return input(prompt).strip()


def run_menu(library: Library) -> None:
    print(f"Welcome to {library.name}!")
    while True:
        print(MENU)
        try:
            choice = ask("Choose an option: ")
            if choice == "0":
                print("Goodbye!")
                return
            elif choice == "1":
                for book in library.books:
                    print(f"  {book.isbn}  {book}")
            elif choice == "2":
                results = library.search(ask("Search for: "))
                print("\n".join(f"  {b.isbn}  {b}" for b in results) or "  No matches.")
            elif choice == "3":
                book = Book(ask("ISBN: "), ask("Title: "), ask("Author: "), int(ask("Year: ")), int(ask("Copies: ")))
                print("  Added:", library.add_book(book))
            elif choice == "4":
                for member in library.members:
                    print(" ", member)
            elif choice == "5":
                loan = library.borrow(ask("Member ID: "), ask("ISBN: "))
                print(f"  {loan.member.name} borrowed {loan.book.title!r}, due {loan.due_on.isoformat()}")
            elif choice == "6":
                fine = library.return_book(ask("Member ID: "), ask("ISBN: "))
                print(f"  Returned. Fine: ${fine:.2f}")
            elif choice == "7":
                overdue = library.overdue_loans()
                for loan in overdue:
                    print(f"  {loan.member.name}: {loan.book.title!r} - {loan.days_overdue(library.today())} days late")
                if not overdue:
                    print("  Nothing overdue.")
            elif choice == "8":
                left = library.pay_fine(ask("Member ID: "), float(ask("Amount: $")))
                print(f"  Thanks! Still owed: ${left:.2f}")
            elif choice == "9":
                print(library.report())
            else:
                print("  Please choose a number from the menu.")
        except (LibraryError, ValueError) as error:
            print(f"  Sorry: {error}")
        except NotImplementedError as error:
            print(f"  Not built yet: {error} (see the TODOs in starter.py)")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return


# =============================================================================
# 7. PROGRESS CHECK (done) - run:  python starter.py --demo
# =============================================================================
# Each step builds a fresh library and checks one part of your work.
# You don't need to understand this code to use it.
class FakeClock:
    def __init__(self, start: date) -> None:
        self.current = start

    def __call__(self) -> date:
        return self.current

    def advance(self, days: int) -> None:
        self.current += timedelta(days=days)


def _fresh_library():
    clock = FakeClock(date(2026, 1, 5))
    library = Library("Test Library", today=clock)
    library.add_book(Book("111", "Dune", "Frank Herbert", 1965))
    library.add_book(Book("222", "1984", "George Orwell", 1949, copies=2))
    library.add_book(Book("333", "Emma", "Jane Austen", 1815))
    library.add_book(Book("444", "Ulysses", "James Joyce", 1922))
    library.add_member(Member("M1", "Ana"))
    library.add_member(Member("M2", "Ben", MembershipType.PREMIUM))
    return library, clock


def _step1():
    book = Book("1", "Dune", "Frank Herbert", 1965, copies=3)
    assert book.available == 3, "a new Book should start with available == copies"
    assert book.matches("herb") and book.matches("DUNE"), "matches() should ignore case and check title/author"
    assert not book.matches("orwell"), "matches('orwell') should be False for Dune"
    try:
        Book("2", "Ghost", "Nobody", 2000, copies=0)
    except ValueError:
        return
    raise AssertionError("Book with copies=0 should raise ValueError")


def _step2():
    book, member = Book("1", "Dune", "Frank Herbert", 1965), Member("M1", "Ana")
    loan = Loan(book, member, date(2026, 1, 1), due_on=date(2026, 1, 15))
    member.loans.append(loan)
    assert member.active_loans == [loan], "active_loans should include unreturned loans"
    assert loan.days_overdue(date(2026, 1, 10)) == 0, "not late before the due date"
    assert loan.days_overdue(date(2026, 1, 20)) == 5, "5 days late on Jan 20"
    assert loan.fine(date(2026, 1, 20)) == 1.25, "5 days x $0.25 = $1.25"
    assert loan.fine(date(2026, 6, 1)) == MAX_FINE_PER_LOAN, "fines are capped at MAX_FINE_PER_LOAN"
    assert loan.is_overdue(date(2026, 1, 20)) is True, "is_overdue after the due date"


def _step3():
    library, _ = _fresh_library()
    library.add_book(Book("111", "Dune", "Frank Herbert", 1965))   # same ISBN again
    assert library.find_book("111").copies == 2, "adding an existing ISBN should add copies"
    assert [b.title for b in library.search("ja")] == ["Emma", "Ulysses"], "search('ja') -> Emma, Ulysses"
    assert library.find_member("M1").name == "Ana", "find_member('M1') should return Ana"
    for action, error in ((lambda: library.find_book("999"), BookNotFoundError),
                          (lambda: library.find_member("M9"), MemberNotFoundError),
                          (lambda: library.add_member(Member("M1", "Dup")), LibraryError)):
        try:
            action()
        except error:
            continue
        raise AssertionError(f"expected {error.__name__}")


def _step4():
    library, _ = _fresh_library()
    loan = library.borrow("M1", "111")
    assert loan.due_on == date(2026, 1, 19), "standard loans are due after 14 days"
    assert library.find_book("111").available == 0, "borrowing should reduce available"
    assert library.borrow("M2", "222").due_on == date(2026, 1, 26), "premium loans last 21 days"
    rules = (("M2", "111", BookUnavailableError), ("M1", "111", LoanError))
    for member_id, isbn, error in rules:
        try:
            library.borrow(member_id, isbn)
        except error:
            continue
        raise AssertionError(f"borrow({member_id!r}, {isbn!r}) should raise {error.__name__}")
    library.borrow("M1", "222")
    library.borrow("M1", "333")
    try:
        library.borrow("M1", "444")
    except BorrowLimitError:
        return
    raise AssertionError("a 4th book for a standard member should raise BorrowLimitError")


def _step5():
    library, clock = _fresh_library()
    library.borrow("M1", "111")
    clock.advance(20)                                   # 6 days late
    assert len(library.overdue_loans()) == 1, "one loan should be overdue after 20 days"
    assert library.return_book("M1", "111") == 1.5, "6 days late -> $1.50 fine"
    assert library.find_member("M1").fines_owed == 1.5, "the fine should be added to fines_owed"
    try:
        library.borrow("M1", "222")
    except OutstandingFinesError:
        pass
    else:
        raise AssertionError("members who owe fines can't borrow (OutstandingFinesError)")
    assert library.pay_fine("M1", 1.5) == 0, "paying everything leaves 0 owed"


def _step6():
    library, _ = _fresh_library()
    text = library.report()
    assert isinstance(text, str) and "Test Library" in text, "report() should return a string with the library name"


def run_demo() -> None:
    print("Library project - progress check\n")
    steps = [
        ("Step 1 - Book: available copies and matches()", _step1),
        ("Step 2 - Member.active_loans and Loan fines", _step2),
        ("Step 3 - Library catalogue, members and search", _step3),
        ("Step 4 - Borrowing and the borrowing rules", _step4),
        ("Step 5 - Returns, overdue loans and fines", _step5),
        ("Step 6 - The report", _step6),
    ]
    done = 0
    for label, step in steps:
        try:
            step()
        except NotImplementedError as error:
            print(f"  TODO      {label}  (implement {error})")
        except AssertionError as error:
            print(f"  NOT YET   {label}  -> {error}")
        except Exception as error:
            print(f"  NOT YET   {label}  -> {type(error).__name__}: {error}")
        else:
            print(f"  DONE      {label}")
            done += 1
    print(f"\n{done}/{len(steps)} steps done.")
    if done == len(steps):
        print("Your library works! Try it for real:  python starter.py")


def main() -> None:
    if "--demo" in sys.argv:
        run_demo()
        return
    library = Library("City Library")
    try:
        seed(library)
    except NotImplementedError as error:
        print(f"Can't start the menu yet - implement {error} first (run: python starter.py --demo)")
        return
    run_menu(library)


if __name__ == "__main__":
    main()
