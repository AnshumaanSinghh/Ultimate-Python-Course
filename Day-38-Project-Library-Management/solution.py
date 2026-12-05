"""
Day 38 - Project: Library Management System (reference solution)
=================================================================

An object-oriented library system with books, members, loans, due dates,
late fines, search and borrowing rules.

Usage
-----
    python solution.py          # interactive menu
    python solution.py --demo   # scripted demo (no typing needed)

How the code is organised (read it in this order)
-------------------------------------------------
1. Settings          - the library's rules as named constants
2. Exceptions        - one error class per rule that can be broken
3. MembershipType    - an Enum: each membership has its own limits
4. Book, Member, Loan - dataclasses that HOLD data and small behaviours
5. Library           - the class that ENFORCES the rules (the "service")
6. The menu          - the user interface; it only talks to Library
7. The demo          - a scripted tour with a fake, controllable clock

Concepts used: classes (Day 31), class methods (32), custom exceptions (22),
properties (36), dataclasses and enums (37), dates (24) and dicts (11).
"""

from __future__ import annotations  # lets us write "Loan" in hints before Loan exists

import sys
from dataclasses import dataclass, field
from datetime import date, timedelta
from enum import Enum

# =============================================================================
# 1. SETTINGS - the library's rules in one place
# =============================================================================
# NOTE: Named constants beat "magic numbers" scattered in the code. To change
#       the fine, you edit ONE line here instead of hunting through the file.
FINE_PER_DAY = 0.25          # dollars charged per day a book is late
MAX_FINE_PER_LOAN = 10.00    # a single loan's fine never goes above this


# =============================================================================
# 2. EXCEPTIONS - one class per rule that can be broken
# =============================================================================
# A shared base class lets callers catch EVERY library problem with one
# `except LibraryError`, while still being able to catch specific ones.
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
# 3. MEMBERSHIP TYPES - an Enum with behaviour
# =============================================================================
class MembershipType(Enum):
    STANDARD = "standard"
    PREMIUM = "premium"

    # PRO TIP: keeping the limits next to the enum means adding a new tier
    #          (e.g. STUDENT) is a change in ONE place.
    @property
    def borrow_limit(self) -> int:
        return {MembershipType.STANDARD: 3, MembershipType.PREMIUM: 6}[self]

    @property
    def loan_days(self) -> int:
        return {MembershipType.STANDARD: 14, MembershipType.PREMIUM: 21}[self]


# =============================================================================
# 4. THE DATA CLASSES
# =============================================================================
@dataclass
class Book:
    """A title in the catalogue. One Book can have several physical copies."""

    isbn: str
    title: str
    author: str
    year: int
    copies: int = 1
    available: int = field(init=False)   # computed, not passed in

    def __post_init__(self) -> None:
        if self.copies < 1:
            raise ValueError("a book needs at least one copy")
        self.available = self.copies     # every copy starts on the shelf

    def matches(self, query: str) -> bool:
        """True if the query appears in the title, author or ISBN (any case)."""
        query = query.casefold()          # casefold() = lower() that also handles e.g. German "ss"
        return any(query in text.casefold() for text in (self.title, self.author, self.isbn))

    def __str__(self) -> str:
        return f"{self.title} by {self.author} ({self.year}) [{self.available}/{self.copies} available]"


@dataclass
class Member:
    """A person who can borrow books."""

    member_id: str
    name: str
    membership: MembershipType = MembershipType.STANDARD
    fines_owed: float = 0.0
    # repr=False: a Loan points back to its Member, so printing loans inside
    # the member's repr would recurse forever.
    loans: list[Loan] = field(default_factory=list, repr=False)

    @property
    def active_loans(self) -> list[Loan]:
        """Loans that haven't been returned yet."""
        return [loan for loan in self.loans if loan.returned_on is None]

    def __str__(self) -> str:
        return (
            f"{self.member_id} {self.name} ({self.membership.value}) - "
            f"{len(self.active_loans)}/{self.membership.borrow_limit} books, "
            f"fines ${self.fines_owed:.2f}"
        )


@dataclass
class Loan:
    """One copy of a book lent to one member."""

    book: Book
    member: Member
    borrowed_on: date
    due_on: date
    returned_on: date | None = None

    def days_overdue(self, today: date) -> int:
        """Whole days past the due date (0 if not late)."""
        end = self.returned_on or today   # once returned, the clock stops
        return max(0, (end - self.due_on).days)

    def fine(self, today: date) -> float:
        return min(self.days_overdue(today) * FINE_PER_DAY, MAX_FINE_PER_LOAN)

    def is_overdue(self, today: date) -> bool:
        return self.returned_on is None and today > self.due_on


# =============================================================================
# 5. THE LIBRARY - where the rules live
# =============================================================================
class Library:
    """Holds the catalogue, members and loans, and enforces the rules.

    `today` is a function that returns the current date. Normally it's
    date.today, but tests and the demo pass a fake clock - this trick is
    called DEPENDENCY INJECTION and it makes date logic easy to test.
    """

    def __init__(self, name: str, today=date.today) -> None:
        self.name = name
        self._today = today
        self._books: dict[str, Book] = {}       # isbn -> Book (fast lookups)
        self._members: dict[str, Member] = {}   # member_id -> Member
        self._loans: list[Loan] = []            # full history, including returned

    def today(self) -> date:
        """The library's idea of 'today' (real or fake clock)."""
        return self._today()

    # ---- catalogue -----------------------------------------------------------
    def add_book(self, book: Book) -> Book:
        """Add a book. Adding an ISBN that already exists adds more copies."""
        existing = self._books.get(book.isbn)
        if existing:
            existing.copies += book.copies
            existing.available += book.copies
            return existing
        self._books[book.isbn] = book
        return book

    def find_book(self, isbn: str) -> Book:
        try:
            return self._books[isbn]
        except KeyError:
            # "from None" hides the KeyError so the user sees one clear error.
            raise BookNotFoundError(f"no book with ISBN {isbn!r}") from None

    def search(self, query: str) -> list[Book]:
        return sorted((b for b in self._books.values() if b.matches(query)), key=lambda b: b.title)

    @property
    def books(self) -> list[Book]:
        return sorted(self._books.values(), key=lambda b: b.title)

    # ---- members -------------------------------------------------------------
    def add_member(self, member: Member) -> Member:
        if member.member_id in self._members:
            raise LibraryError(f"member ID {member.member_id!r} is already taken")
        self._members[member.member_id] = member
        return member

    def find_member(self, member_id: str) -> Member:
        try:
            return self._members[member_id]
        except KeyError:
            raise MemberNotFoundError(f"no member with ID {member_id!r}") from None

    @property
    def members(self) -> list[Member]:
        return sorted(self._members.values(), key=lambda m: m.member_id)

    # ---- loans ---------------------------------------------------------------
    def borrow(self, member_id: str, isbn: str) -> Loan:
        """Lend a copy of a book. Raises a LibraryError if any rule is broken."""
        member = self.find_member(member_id)
        book = self.find_book(isbn)

        # Check every rule BEFORE changing anything, so a failed borrow
        # leaves the library exactly as it was.
        if member.fines_owed > 0:
            raise OutstandingFinesError(f"{member.name} owes ${member.fines_owed:.2f} - please pay first")
        if len(member.active_loans) >= member.membership.borrow_limit:
            raise BorrowLimitError(
                f"{member.name} has reached the limit of {member.membership.borrow_limit} books"
            )
        if any(loan.book is book for loan in member.active_loans):
            raise LoanError(f"{member.name} already has a copy of {book.title!r}")
        if book.available == 0:
            raise BookUnavailableError(f"all copies of {book.title!r} are on loan")

        today = self.today()
        loan = Loan(book, member, borrowed_on=today, due_on=today + timedelta(days=member.membership.loan_days))
        book.available -= 1
        member.loans.append(loan)
        self._loans.append(loan)
        return loan

    def return_book(self, member_id: str, isbn: str) -> float:
        """Return a book. Returns the fine charged (0.0 if on time)."""
        member = self.find_member(member_id)
        book = self.find_book(isbn)
        for loan in member.active_loans:
            if loan.book is book:
                loan.returned_on = self.today()
                book.available += 1
                fine = loan.fine(loan.returned_on)
                member.fines_owed = round(member.fines_owed + fine, 2)
                return fine
        raise LoanError(f"{member.name} hasn't borrowed {book.title!r}")

    def pay_fine(self, member_id: str, amount: float) -> float:
        """Pay towards a member's fines. Returns what is still owed."""
        member = self.find_member(member_id)
        if amount <= 0:
            raise ValueError("payment must be positive")
        if amount > member.fines_owed:
            raise ValueError(f"payment is more than the ${member.fines_owed:.2f} owed")
        member.fines_owed = round(member.fines_owed - amount, 2)
        return member.fines_owed

    def overdue_loans(self) -> list[Loan]:
        today = self.today()
        return sorted((loan for loan in self._loans if loan.is_overdue(today)), key=lambda loan: loan.due_on)

    def report(self) -> str:
        """A multi-line summary of the library's state."""
        today = self.today()
        total = sum(b.copies for b in self._books.values())
        out = sum(b.copies - b.available for b in self._books.values())
        lines = [
            f"{self.name} - report for {today.isoformat()}",
            f"  Titles: {len(self._books)}   Copies: {total}   On loan: {out}",
            f"  Members: {len(self._members)}   Overdue loans: {len(self.overdue_loans())}",
            f"  Unpaid fines: ${sum(m.fines_owed for m in self._members.values()):.2f}",
        ]
        return "\n".join(lines)


# =============================================================================
# 6. THE INTERACTIVE MENU
# =============================================================================
# NOTE: The menu only collects input and prints results. All the rules live in
#       Library. Keeping the user interface separate from the "business logic"
#       means you could later add a web or GUI front-end without touching Library.
def seed(library: Library) -> None:
    """Fill a library with sample data."""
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
                    days = loan.days_overdue(library.today())
                    print(f"  {loan.member.name}: {loan.book.title!r} - {days} days late")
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
            # Every expected problem becomes a friendly message, and the menu
            # keeps running. Unexpected bugs still crash loudly (good!).
            print(f"  Sorry: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return


# =============================================================================
# 7. THE SCRIPTED DEMO
# =============================================================================
class FakeClock:
    """A pretend clock, so the demo prints the same dates every time."""

    def __init__(self, start: date) -> None:
        self.current = start

    def __call__(self) -> date:          # makes the object callable like date.today()
        return self.current

    def advance(self, days: int) -> None:
        self.current += timedelta(days=days)


def attempt(description: str, action) -> None:
    """Run one demo step and print either the result or the rule it broke."""
    try:
        result = action()
        print(f"  OK      {description}" + (f" -> {result}" if result is not None else ""))
    except LibraryError as error:
        print(f"  REFUSED {description} -> {type(error).__name__}: {error}")


def run_demo() -> None:
    clock = FakeClock(date(2026, 1, 5))
    library = Library("City Library", today=clock)
    seed(library)

    print(f"--- {clock().isoformat()}: the library opens ---")
    for book in library.books:
        print("  ", book)

    print("\n--- Searching for 'an' (matches titles, authors and ISBNs) ---")
    for book in library.search("an"):
        print("  ", book)

    print("\n--- Borrowing ---")
    attempt("Ana borrows The Hobbit", lambda: library.borrow("M001", "978-0547928227").due_on)
    attempt("Ana borrows 1984", lambda: library.borrow("M001", "978-0451524935").due_on)
    attempt("Ben borrows 1984 (the 2nd copy)", lambda: library.borrow("M002", "978-0451524935").due_on)
    attempt("Ben borrows The Hobbit", lambda: library.borrow("M002", "978-0547928227"))
    attempt("Ana borrows 1984 again", lambda: library.borrow("M001", "978-0451524935"))
    attempt("Ana borrows Dune", lambda: library.borrow("M001", "978-0441172719").due_on)
    attempt("Ana borrows Clean Code (4th book)", lambda: library.borrow("M001", "978-0132350884"))
    attempt("Unknown member M999 borrows Dune", lambda: library.borrow("M999", "978-0441172719"))

    clock.advance(20)
    print(f"\n--- {clock().isoformat()}: 20 days later ---")
    for loan in library.overdue_loans():
        print(f"  OVERDUE {loan.member.name}: {loan.book.title!r} was due {loan.due_on.isoformat()}"
              f" ({loan.days_overdue(clock())} days, fine so far ${loan.fine(clock()):.2f})")
    print("  (Ben is premium: 21-day loans, so he isn't late yet.)")

    print("\n--- Returns and fines ---")
    attempt("Ana returns The Hobbit (fine charged)", lambda: f"${library.return_book('M001', '978-0547928227'):.2f}")
    attempt("Ana returns Dune", lambda: f"${library.return_book('M001', '978-0441172719'):.2f}")
    attempt("Ana borrows Clean Code while owing fines", lambda: library.borrow("M001", "978-0132350884"))
    attempt("Ana pays $3.00", lambda: f"still owes ${library.pay_fine('M001', 3.00):.2f}")
    attempt("Ana borrows Clean Code", lambda: library.borrow("M001", "978-0132350884").due_on)
    attempt("Ben returns a book he never borrowed", lambda: library.return_book("M002", "978-0441172719"))

    print("\n--- Members ---")
    for member in library.members:
        print("  ", member)

    print()
    print(library.report())


# =============================================================================
# ENTRY POINT
# =============================================================================
def main() -> None:
    if "--demo" in sys.argv:
        run_demo()
        return
    library = Library("City Library")
    seed(library)
    run_menu(library)


if __name__ == "__main__":
    main()
