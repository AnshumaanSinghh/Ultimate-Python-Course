"""
Day 47 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom tells you which exercises pass. Each test
   builds a fresh in-memory database and passes its connection to you.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge

Golden rule for today: put values into SQL with ? placeholders - NEVER with
f-strings or + concatenation.
"""

import sqlite3


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Create a table
# -----------------------------------------------------------------------------
def create_students_table(conn):
    """Create a table called `students` with these columns:
        id     INTEGER PRIMARY KEY
        name   TEXT NOT NULL
        grade  INTEGER
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Insert a row and return its id
# -----------------------------------------------------------------------------
def add_student(conn, name, grade):
    """Insert one student into `students` (using ? placeholders), commit,
    and return the new row's id (hint: cursor.lastrowid).

    >>> add_student(conn, "Ana", 91)
    1
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Query with WHERE and ORDER BY
# -----------------------------------------------------------------------------
def get_top_students(conn, min_grade):
    """Return a list of (name, grade) tuples for students whose grade is at
    least `min_grade`, highest grade first; ties sorted by name A-Z.

    >>> get_top_students(conn, 80)
    [('Ana', 91), ('Ben', 85), ('Cid', 85)]
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Update and count changed rows
# -----------------------------------------------------------------------------
def update_grade(conn, name, new_grade):
    """Set the grade of every student called `name` to `new_grade`, commit,
    and return how many rows were changed (hint: cursor.rowcount).

    >>> update_grade(conn, "Ben", 88)
    1
    >>> update_grade(conn, "Nobody", 50)
    0
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Log in safely (no SQL injection)
# -----------------------------------------------------------------------------
def login(conn, username, password):
    """The table users(id, username, password) already exists.
    Return the user's id if BOTH username and password match, otherwise None.

    The test will try to break in with inputs like  "' OR '1'='1"  -
    your query must use placeholders so that attack fails.

    >>> login(conn, "alice", "s3cret")
    1
    >>> login(conn, "alice", "' OR '1'='1") is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Bank transfer in a transaction
# -----------------------------------------------------------------------------
def transfer(conn, from_id, to_id, amount):
    """Move `amount` from account `from_id` to account `to_id`.
    The table is accounts(id INTEGER PRIMARY KEY, owner TEXT, balance REAL).

    Rules:
      - If amount <= 0, raise ValueError.
      - If the sender's balance is smaller than amount, raise ValueError and
        change NOTHING.
      - Both updates must happen in ONE transaction (use `with conn:`), so
        they either both happen or neither does.
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Top authors report with JOIN + GROUP BY
# -----------------------------------------------------------------------------
def top_authors(conn, n):
    """Tables:
        authors(id INTEGER PRIMARY KEY, name TEXT)
        books(id INTEGER PRIMARY KEY, title TEXT, author_id INTEGER, rating REAL)

    Return a list of at most `n` dicts, one per author who has at least one
    book, like:
        {"author": "Guido", "books": 3, "avg_rating": 4.33}
    Sort by number of books (most first), then by avg_rating (highest first).
    avg_rating is rounded to 2 decimal places.
    Do the counting, averaging, sorting and limiting IN SQL (JOIN, GROUP BY,
    ORDER BY, LIMIT) - not in Python. Tip: conn.row_factory = sqlite3.Row
    lets you turn rows into dicts with dict(row).
    """
    pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner.
# =============================================================================
def _check(label, test):
    """Run one test function and print PASS/FAIL without crashing."""
    try:
        test()
    except AssertionError as error:
        print(f"  [FAIL] {label} -> {error}")
        return False
    except Exception as error:  # a bug in the exercise code
        print(f"  [FAIL] {label} -> {type(error).__name__}: {error}")
        return False
    print(f"  [PASS] {label}")
    return True


def _students_db():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT NOT NULL, grade INTEGER)")
    conn.executemany("INSERT INTO students (name, grade) VALUES (?, ?)",
                     [("Ana", 91), ("Cid", 85), ("Ben", 85), ("Dee", 72)])
    conn.commit()
    return conn


def _test_ex1():
    conn = sqlite3.connect(":memory:")
    try:
        create_students_table(conn)
        columns = {row[1]: row[2].upper() for row in conn.execute("PRAGMA table_info(students)")}
        assert columns, "the table `students` should exist"
        assert columns == {"id": "INTEGER", "name": "TEXT", "grade": "INTEGER"}, f"columns should be id, name, grade - got {columns}"
        not_null = {row[1]: row[3] for row in conn.execute("PRAGMA table_info(students)")}
        assert not_null["name"] == 1, "name should be NOT NULL"
    finally:
        conn.close()


def _test_ex2():
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT NOT NULL, grade INTEGER)")
        assert add_student(conn, "Ana", 91) == 1, "the first student should get id 1"
        assert add_student(conn, "O'Brien", 77) == 2, "the second student should get id 2 (names with ' must work!)"
        rows = conn.execute("SELECT name, grade FROM students ORDER BY id").fetchall()
        assert rows == [("Ana", 91), ("O'Brien", 77)], f"rows in the table: {rows}"
        assert not conn.in_transaction, "remember to commit"
    finally:
        conn.close()


def _test_ex3():
    conn = _students_db()
    try:
        got = get_top_students(conn, 80)
        assert got == [("Ana", 91), ("Ben", 85), ("Cid", 85)], f"got {got}"
        assert get_top_students(conn, 95) == [], "no student has 95 or more"
    finally:
        conn.close()


def _test_ex4():
    conn = _students_db()
    try:
        assert update_grade(conn, "Ben", 88) == 1, "one row should change"
        assert conn.execute("SELECT grade FROM students WHERE name = 'Ben'").fetchone() == (88,), "Ben's grade should be 88"
        assert update_grade(conn, "Nobody", 50) == 0, "no rows match 'Nobody'"
        assert not conn.in_transaction, "remember to commit"
    finally:
        conn.close()


def _test_ex5():
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
        conn.executemany("INSERT INTO users (username, password) VALUES (?, ?)", [("alice", "s3cret"), ("bob", "hunter2")])
        assert login(conn, "alice", "s3cret") == 1, "correct details should return alice's id (1)"
        assert login(conn, "bob", "hunter2") == 2, "correct details should return bob's id (2)"
        assert login(conn, "alice", "wrong") is None, "a wrong password should return None"
        assert login(conn, "alice", "' OR '1'='1") is None, "SQL injection in the password got in! Use ? placeholders"
        assert login(conn, "' OR '1'='1' --", "x") is None, "SQL injection in the username got in! Use ? placeholders"
    finally:
        conn.close()


def _test_ex6():
    conn = sqlite3.connect(":memory:")
    try:
        conn.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY, owner TEXT, balance REAL)")
        conn.executemany("INSERT INTO accounts (owner, balance) VALUES (?, ?)", [("Ana", 100.0), ("Ben", 50.0)])
        conn.commit()

        def balances():
            return [row[0] for row in conn.execute("SELECT balance FROM accounts ORDER BY id")]

        transfer(conn, 1, 2, 30)
        assert balances() == [70.0, 80.0], f"after moving 30 from Ana to Ben, expected [70.0, 80.0], got {balances()}"
        for bad_amount in (500, 0, -5):
            try:
                transfer(conn, 1, 2, bad_amount)
            except ValueError:
                pass
            else:
                raise AssertionError(f"transfer of {bad_amount} should raise ValueError")
        assert balances() == [70.0, 80.0], f"failed transfers must change nothing, got {balances()}"
        assert not conn.in_transaction, "the transaction should be committed or rolled back"
    finally:
        conn.close()


def _test_ex7():
    conn = sqlite3.connect(":memory:")
    try:
        conn.executescript("""
            CREATE TABLE authors (id INTEGER PRIMARY KEY, name TEXT);
            CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT, author_id INTEGER, rating REAL);
            INSERT INTO authors (name) VALUES ('Guido'), ('Ada'), ('Grace'), ('Linus');
            INSERT INTO books (title, author_id, rating) VALUES
                ('P1', 1, 4.0), ('P2', 1, 5.0), ('P3', 1, 4.0),
                ('A1', 2, 5.0), ('A2', 2, 4.5),
                ('G1', 3, 4.0), ('G2', 3, 4.0);
        """)
        expected = [
            {"author": "Guido", "books": 3, "avg_rating": 4.33},
            {"author": "Ada", "books": 2, "avg_rating": 4.75},
            {"author": "Grace", "books": 2, "avg_rating": 4.0},
        ]
        got = top_authors(conn, 5)
        assert got == expected, f"expected {expected}, got {got}"
        assert top_authors(conn, 1) == expected[:1], "n limits the number of results"
    finally:
        conn.close()


if __name__ == "__main__":
    print("Day 47 - Self-check")
    print("-" * 40)
    results = [
        _check("Exercise 1 - Create a table", _test_ex1),
        _check("Exercise 2 - Insert and return the id", _test_ex2),
        _check("Exercise 3 - WHERE and ORDER BY", _test_ex3),
        _check("Exercise 4 - Update", _test_ex4),
        _check("Exercise 5 - Safe login", _test_ex5),
        _check("Exercise 6 - Transaction", _test_ex6),
        _check("Exercise 7 - Top authors report", _test_ex7),
    ]
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
