"""
Day 47 - Databases with SQLite
==============================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

SQLite is a complete SQL database engine that ships INSIDE Python - no server
to install. The whole database lives in a single file (or in memory).
SQL keywords are written in UPPER CASE below by convention; SQL itself is
case-insensitive.
"""

import os
import sqlite3
import tempfile
from contextlib import closing


def header(title):
    """Print a section divider."""
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


# =============================================================================
# 1. CONNECTING
# =============================================================================
header("1. Connecting to a database")

# ":memory:" creates a brand-new database in RAM - perfect for learning and
# tests. It disappears when the connection closes. For a real app you'd pass
# a file name instead, e.g. sqlite3.connect("shop.db").
conn = sqlite3.connect(":memory:")
print(f"  Python's sqlite3 module uses SQLite version {sqlite3.sqlite_version}")

# A CURSOR sends SQL to the database and holds the results.
cur = conn.cursor()
# NOTE: conn.execute(...) is a shortcut that creates a cursor for you.
#       We'll use both styles.


# =============================================================================
# 2. CREATING A TABLE
# =============================================================================
header("2. CREATE TABLE - defining the shape of your data")

# A TABLE is like a spreadsheet: each COLUMN has a name and a type, each ROW
# is one record.
cur.execute("""
    CREATE TABLE products (
        id       INTEGER PRIMARY KEY,           -- unique id, filled in automatically
        name     TEXT    NOT NULL UNIQUE,       -- required, no duplicates
        price    REAL    NOT NULL CHECK (price >= 0),
        category TEXT    DEFAULT 'misc',
        stock    INTEGER DEFAULT 0
    )
""")
# NOTE: "--" starts a comment inside SQL, like "#" in Python.
print("  Table 'products' created.")

# PRAGMA table_info lists the columns of a table.
for column in conn.execute("PRAGMA table_info(products)"):
    print(f"    column {column[1]:<9} type {column[2]}")


# =============================================================================
# 3. INSERTING DATA - ALWAYS WITH PARAMETERS
# =============================================================================
header("3. INSERT - adding rows (with ? placeholders)")

# The ? marks are PLACEHOLDERS. sqlite3 fills them in SAFELY from the tuple.
cur.execute(
    "INSERT INTO products (name, price, category, stock) VALUES (?, ?, ?, ?)",
    ("Keyboard", 49.99, "electronics", 10),
)
print(f"  Inserted Keyboard with id {cur.lastrowid}")   # the new row's id

# Named placeholders (:name) read values from a dict - clearer for many columns.
cur.execute(
    "INSERT INTO products (name, price, category, stock) VALUES (:name, :price, :category, :stock)",
    {"name": "Mouse", "price": 19.99, "category": "electronics", "stock": 25},
)

# executemany runs the same statement once per item - fast for bulk inserts.
more_products = [
    ("Notebook", 3.50, "stationery", 100),
    ("Pen", 1.20, "stationery", 300),
    ("Monitor", 189.00, "electronics", 4),
    ("Desk Lamp", 24.50, "home", 0),
]
cur.executemany("INSERT INTO products (name, price, category, stock) VALUES (?, ?, ?, ?)", more_products)
print(f"  Bulk-inserted {cur.rowcount} more products")

# COMMIT saves the changes permanently. Until then they're only "pending".
conn.commit()
# GOTCHA: forgetting conn.commit() is the classic sqlite3 bug - your program
#         runs fine, but the data is gone the next time you open the file.

# Constraints protect your data. Inserting a duplicate name breaks UNIQUE:
try:
    conn.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Pen", 2.00))
except sqlite3.IntegrityError as error:
    print(f"  IntegrityError: {error}")
conn.rollback()   # undo the failed attempt's pending transaction


# =============================================================================
# 4. QUERYING DATA WITH SELECT
# =============================================================================
header("4. SELECT - reading rows")

# fetchall() returns a list of TUPLES, one per row.
rows = conn.execute("SELECT name, price FROM products ORDER BY price DESC").fetchall()
print("  All products, most expensive first:")
for name, price in rows:                       # unpack each tuple
    print(f"    {name:<10} {price:>8.2f}")

# WHERE filters rows. Values still go through placeholders!
cheap = conn.execute("SELECT name FROM products WHERE price < ? ORDER BY name", (10,)).fetchall()
print(f"  Under 10: {[row[0] for row in cheap]}")
# GOTCHA: (10,) - a one-item tuple needs the trailing comma. (10) is just 10.

# fetchone() returns ONE row (or None if there's nothing).
row = conn.execute("SELECT price FROM products WHERE name = ?", ("Mouse",)).fetchone()
print(f"  Mouse costs {row[0]}")
missing = conn.execute("SELECT price FROM products WHERE name = ?", ("Laptop",)).fetchone()
print(f"  Laptop query returned: {missing}")

# LIKE does simple pattern matching: % = any characters.
with_o = conn.execute("SELECT name FROM products WHERE name LIKE ? ORDER BY name", ("%o%",)).fetchall()
print(f"  Names containing 'o': {[r[0] for r in with_o]}")

# Aggregate functions summarise many rows: COUNT, SUM, AVG, MIN, MAX.
# GROUP BY makes one summary row per category.
print("  Per category:")
query = """
    SELECT category, COUNT(*) AS items, ROUND(AVG(price), 2) AS avg_price, SUM(stock) AS total_stock
    FROM products
    GROUP BY category
    ORDER BY items DESC, category
"""
for category, items, avg_price, total_stock in conn.execute(query):
    print(f"    {category:<12} items={items}  avg_price={avg_price:<7} stock={total_stock}")


# =============================================================================
# 5. UPDATE AND DELETE
# =============================================================================
header("5. UPDATE and DELETE")

cur = conn.execute("UPDATE products SET price = price * 0.9 WHERE category = ?", ("stationery",))
print(f"  10% off stationery: {cur.rowcount} rows updated")   # rowcount = rows changed

cur = conn.execute("DELETE FROM products WHERE stock = 0")
print(f"  Removed out-of-stock products: {cur.rowcount} row deleted")
conn.commit()
# GOTCHA: UPDATE or DELETE WITHOUT a WHERE clause changes EVERY row.
#         Always double-check your WHERE before running them.


# =============================================================================
# 6. SQL INJECTION - WHY PLACEHOLDERS MATTER
# =============================================================================
header("6. SQL injection - never build SQL with f-strings")

conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
conn.executemany("INSERT INTO users (username, password) VALUES (?, ?)",
                 [("alice", "s3cret"), ("bob", "hunter2")])

# Imagine this text came from a login form typed by an attacker:
evil_input = "nobody' OR '1'='1"

# UNSAFE: the input is pasted INTO the SQL, so it CHANGES the query itself.
unsafe_sql = f"SELECT username FROM users WHERE username = '{evil_input}'"
print(f"  Unsafe SQL becomes: {unsafe_sql}")
print(f"  Unsafe result:  {conn.execute(unsafe_sql).fetchall()}   <- leaked EVERY user!")

# SAFE: the input is sent separately as DATA, never as SQL code.
safe = conn.execute("SELECT username FROM users WHERE username = ?", (evil_input,)).fetchall()
print(f"  Safe result:    {safe}   <- treated as a strange username, matches nothing")
# PRO TIP: placeholders work for VALUES only - not table or column names.
#          If a column name must vary, choose it from a fixed allow-list.


# =============================================================================
# 7. TRANSACTIONS - ALL OR NOTHING
# =============================================================================
header("7. Transactions - all or nothing")

conn.execute("CREATE TABLE accounts (owner TEXT PRIMARY KEY, balance REAL CHECK (balance >= 0))")
conn.executemany("INSERT INTO accounts VALUES (?, ?)", [("Ana", 100.0), ("Ben", 50.0)])
conn.commit()


def show_balances():
    print("   ", dict(conn.execute("SELECT owner, balance FROM accounts ORDER BY owner")))


def transfer(sender, receiver, amount):
    # "with conn:" starts a transaction. If the block finishes normally it
    # COMMITS; if an exception escapes it ROLLS BACK every change in the block.
    with conn:
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE owner = ?", (amount, receiver))
        conn.execute("UPDATE accounts SET balance = balance - ? WHERE owner = ?", (amount, sender))


transfer("Ana", "Ben", 30)
print("  After Ana sends Ben 30:")
show_balances()

try:
    transfer("Ben", "Ana", 500)   # Ben can't afford it: the CHECK constraint fails
except sqlite3.IntegrityError as error:
    print(f"  Transfer of 500 failed ({error}) - rolled back:")
show_balances()
# NOTE: Ana's +500 ran first, then Ben's -500 failed. Thanks to the
#       transaction, Ana's +500 was undone too. No money appeared from nowhere.
# GOTCHA: "with conn:" commits/rolls back but does NOT close the connection.


# =============================================================================
# 8. ROWS AS DICTIONARIES WITH sqlite3.Row
# =============================================================================
header("8. sqlite3.Row - access columns by name")

conn.row_factory = sqlite3.Row      # every new query now returns Row objects
row = conn.execute("SELECT * FROM products WHERE name = ?", ("Monitor",)).fetchone()
print(f"  row['name'] = {row['name']}, row['price'] = {row['price']}")
print(f"  columns: {row.keys()}")
print(f"  as a dict: {dict(row)}")
conn.row_factory = None             # back to plain tuples


# =============================================================================
# 9. RELATING TABLES WITH JOIN
# =============================================================================
header("9. Two related tables and a JOIN")

conn.execute("PRAGMA foreign_keys = ON")   # SQLite enforces foreign keys only when asked
conn.executescript("""
    CREATE TABLE authors (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE books (
        id        INTEGER PRIMARY KEY,
        title     TEXT NOT NULL,
        author_id INTEGER NOT NULL REFERENCES authors(id)
    );
    INSERT INTO authors (name) VALUES ('Guido'), ('Ada');
    INSERT INTO books (title, author_id) VALUES ('Python Basics', 1), ('Advanced Python', 1), ('Engines', 2);
""")
# executescript runs several statements at once (and commits first).
# GOTCHA: executescript takes NO parameters - use it only for fixed SQL.

query = """
    SELECT authors.name, COUNT(books.id) AS book_count
    FROM authors
    JOIN books ON books.author_id = authors.id
    GROUP BY authors.id
    ORDER BY book_count DESC
"""
for name, count in conn.execute(query):
    print(f"  {name} wrote {count} book(s)")

try:
    conn.execute("INSERT INTO books (title, author_id) VALUES ('Ghost book', 99)")
except sqlite3.IntegrityError as error:
    print(f"  Foreign key protects us: {error}")
conn.rollback()


# =============================================================================
# 10. PRO CORNER
# =============================================================================
header("10. Pro corner")

# EXPLAIN QUERY PLAN shows HOW SQLite will find rows.
conn.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, user_id INTEGER, kind TEXT)")
conn.executemany("INSERT INTO events (user_id, kind) VALUES (?, ?)",
                 ((i % 500, "click") for i in range(5000)))
plan_query = "EXPLAIN QUERY PLAN SELECT * FROM events WHERE user_id = 42"
print(f"  Without an index: {conn.execute(plan_query).fetchone()[-1]}")   # SCAN = read every row
conn.execute("CREATE INDEX idx_events_user ON events(user_id)")
print(f"  With an index:    {conn.execute(plan_query).fetchone()[-1]}")   # SEARCH = jump straight there
# PRO TIP: indexes make reads fast but writes a little slower and use space.
#          Index the columns you filter/join/sort on most often.

conn.close()   # always close connections when you're done

# A FILE database, opened with contextlib.closing so it's ALWAYS closed.
with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "demo.db")
    with closing(sqlite3.connect(path)) as file_conn:
        with file_conn:                      # transaction: commit on success
            file_conn.execute("CREATE TABLE notes (text TEXT)")
            file_conn.execute("INSERT INTO notes VALUES (?)", ("saved to disk",))
        # WAL ("write-ahead logging") lets readers and a writer work at once.
        mode = file_conn.execute("PRAGMA journal_mode = WAL").fetchone()[0]
    with closing(sqlite3.connect(path)) as again:      # reopen: data persisted
        print(f"  Reopened file DB: {again.execute('SELECT text FROM notes').fetchone()[0]!r}"
              f" (journal_mode={mode})")

# PRO TIP: store dates as ISO-8601 TEXT ("2026-12-02T10:30:00") - they sort
#          correctly as text. Python 3.12 deprecated sqlite3's built-in date
#          adapters, so convert explicitly with datetime.isoformat()/fromisoformat().
# PRO TIP: for bigger apps, an ORM (SQLAlchemy) or a query builder maps
#          tables to classes - but knowing raw SQL makes you better at using them.


# =============================================================================
# RECAP
# =============================================================================
header("Recap - today you learned:")
print("- sqlite3.connect() opens a database; ':memory:' for a throwaway one")
print("- CREATE TABLE / INSERT / SELECT / UPDATE / DELETE - the CRUD basics")
print("- ALWAYS use ? placeholders - never f-strings - to prevent SQL injection")
print("- conn.commit() saves; 'with conn:' commits or rolls back as one transaction")
print("- sqlite3.Row gives name-based access; JOIN combines related tables")
print("- Indexes turn full-table SCANs into fast SEARCHes")
print("\nNext up: Day 48 - Automation & CLI Tools. See you there!")
