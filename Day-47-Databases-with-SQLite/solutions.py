"""
Day 47 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
"""

import sqlite3


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Create a table
# -----------------------------------------------------------------------------
def create_students_table(conn):
    """Create the students table."""
    # CREATE TABLE is DDL ("data definition"). In sqlite3 it takes effect
    # immediately - no commit needed (though committing wouldn't hurt).
    conn.execute("""
        CREATE TABLE students (
            id    INTEGER PRIMARY KEY,
            name  TEXT NOT NULL,
            grade INTEGER
        )
    """)
    # PRO VERSION: "CREATE TABLE IF NOT EXISTS students (...)" makes the setup
    #              safe to run every time your app starts.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Insert a row and return its id
# -----------------------------------------------------------------------------
def add_student(conn, name, grade):
    """Insert one student, commit, and return the new id."""
    # The values travel separately from the SQL, so a name like O'Brien (with
    # a quote) can't break the statement - and can't inject SQL either.
    cursor = conn.execute("INSERT INTO students (name, grade) VALUES (?, ?)", (name, grade))
    conn.commit()
    # lastrowid = the id SQLite picked for the INTEGER PRIMARY KEY column.
    return cursor.lastrowid

    # PRO VERSION (SQLite 3.35+): let the database return the id directly:
    #     row = conn.execute("INSERT INTO students (name, grade) VALUES (?, ?) RETURNING id",
    #                        (name, grade)).fetchone()


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Query with WHERE and ORDER BY
# -----------------------------------------------------------------------------
def get_top_students(conn, min_grade):
    """Return (name, grade) tuples with grade >= min_grade, best first."""
    # ORDER BY can sort by several columns: grade (highest first), then name.
    query = "SELECT name, grade FROM students WHERE grade >= ? ORDER BY grade DESC, name ASC"
    return conn.execute(query, (min_grade,)).fetchall()
    # NOTE: (min_grade,) - the trailing comma makes a one-item TUPLE.


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - Update and count changed rows
# -----------------------------------------------------------------------------
def update_grade(conn, name, new_grade):
    """Set the grade for `name`; return how many rows changed."""
    cursor = conn.execute("UPDATE students SET grade = ? WHERE name = ?", (new_grade, name))
    conn.commit()
    return cursor.rowcount      # 0 when no row matched the WHERE


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - Log in safely (no SQL injection)
# -----------------------------------------------------------------------------
def login(conn, username, password):
    """Return the user's id if username AND password match, else None."""
    row = conn.execute(
        "SELECT id FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()
    # fetchone() returns a tuple like (1,) or None when nothing matched.
    return row[0] if row else None

    # GOTCHA: this f-string version lets "' OR '1'='1" log in as the first user:
    #     conn.execute(f"SELECT id FROM users WHERE username = '{username}' "
    #                  f"AND password = '{password}'")
    # PRO TIP: real apps NEVER store plain-text passwords. Store a slow, salted
    #          hash (hashlib.scrypt, or the bcrypt/argon2 libraries) and compare
    #          with hmac.compare_digest to avoid timing attacks.


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Bank transfer in a transaction
# -----------------------------------------------------------------------------
def transfer(conn, from_id, to_id, amount):
    """Move `amount` between accounts atomically."""
    if amount <= 0:
        raise ValueError("amount must be positive")

    # `with conn:` = one transaction. It COMMITS if the block ends normally and
    # ROLLS BACK if an exception escapes - including our own ValueError.
    with conn:
        row = conn.execute("SELECT balance FROM accounts WHERE id = ?", (from_id,)).fetchone()
        if row is None:
            raise ValueError(f"no account with id {from_id}")
        if row[0] < amount:
            raise ValueError("insufficient funds")
        conn.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, from_id))
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, to_id))

    # PRO TIP: "balance = balance - ?" does the maths INSIDE the database, which
    #          avoids a lost-update race if two programs transfer at once.
    # PRO VERSION: let the database enforce the rule too, with
    #     balance REAL CHECK (balance >= 0)
    #     so even buggy code elsewhere can never overdraw an account.


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - Top authors report with JOIN + GROUP BY
# -----------------------------------------------------------------------------
def top_authors(conn, n):
    """Return the top-n authors by book count, then average rating."""
    query = """
        SELECT authors.name                 AS author,
               COUNT(books.id)              AS books,
               ROUND(AVG(books.rating), 2)  AS avg_rating
        FROM authors
        JOIN books ON books.author_id = authors.id   -- inner join: authors with no books drop out
        GROUP BY authors.id                          -- one result row per author
        ORDER BY books DESC, avg_rating DESC
        LIMIT ?
    """
    previous_factory = conn.row_factory
    conn.row_factory = sqlite3.Row          # rows can now be turned into dicts
    try:
        return [dict(row) for row in conn.execute(query, (n,))]
    finally:
        conn.row_factory = previous_factory  # don't leave the caller's connection changed

    # NOTE: the AS aliases become the dict keys - that's why they match exactly.
    # PRO TIP: LEFT JOIN instead of JOIN would KEEP authors with zero books
    #          (COUNT(books.id) is then 0, AVG is NULL -> None in Python).
    # PRO VERSION: set row_factory on the CURSOR instead of the connection, so
    #          nothing global changes:
    #              cursor = conn.cursor()
    #              cursor.row_factory = sqlite3.Row


# =============================================================================
# SELF-CHECK - proves every solution above passes.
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
    print("Day 47 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
