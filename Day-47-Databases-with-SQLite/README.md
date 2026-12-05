# Day 47 - Databases with SQLite

> **Phase 6 - Applied Python & Capstone** · ⏱️ ~75 min · Level: 🟡 Intermediate

[⬅️ Day 46 - HTTP & APIs](../Day-46-HTTP-and-APIs/README.md) · [🏠 Course Home](../README.md) · [Day 48 - Automation & CLI Tools ➡️](../Day-48-Automation-and-CLI-Tools/README.md)

---

## 🎯 What you'll learn today

- What a relational database is, and why you'd use one instead of a JSON file
- How to connect to SQLite with Python's built-in `sqlite3` module
- The **CRUD** basics in SQL: `CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`
- Why **parameterised queries** (`?`) are the only safe way to pass values, and what **SQL injection** is
- How **transactions** keep your data consistent (all or nothing)
- `sqlite3.Row`, `executemany`, `JOIN`, `GROUP BY` and indexes

---

## 📖 Lesson

### 1. Why a database?

On Day 23 you saved data to JSON files. That works until you need to:

- find one record among a million **quickly**,
- let several programs **read and write at once** without corrupting the file,
- guarantee **rules** ("every order must belong to a real customer", "price ≥ 0"),
- ask questions like *"average price per category, most popular first"*.

A **relational database** stores data in **tables** (like spreadsheets) and lets you
query it with **SQL** (Structured Query Language). **SQLite** is a full SQL database that
lives in a single file and is built into Python. It runs inside every phone, browser and
countless apps.

### 2. Connect, create, insert

```python
import sqlite3

conn = sqlite3.connect("shop.db")          # or ":memory:" for a throwaway DB
conn.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id    INTEGER PRIMARY KEY,         -- filled in automatically
        name  TEXT NOT NULL UNIQUE,
        price REAL NOT NULL CHECK (price >= 0)
    )
""")
conn.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Keyboard", 49.99))
conn.commit()                              # save the changes!
```

The `?` marks are **placeholders**. `sqlite3` fills them in safely from the tuple.
`executemany` inserts many rows in one call:

```python
rows = [("Mouse", 19.99), ("Pen", 1.20)]
conn.executemany("INSERT INTO products (name, price) VALUES (?, ?)", rows)
```

### 3. Read with `SELECT`

```python
for name, price in conn.execute("SELECT name, price FROM products WHERE price < ? ORDER BY price", (50,)):
    print(name, price)

row = conn.execute("SELECT price FROM products WHERE name = ?", ("Pen",)).fetchone()   # one row or None
everything = conn.execute("SELECT * FROM products").fetchall()                          # list of tuples
```

| SQL piece | Does |
|-----------|------|
| `WHERE price < 50` | filter rows |
| `ORDER BY price DESC` | sort (`DESC` = largest first) |
| `LIMIT 5` | at most 5 rows |
| `LIKE '%pen%'` | simple pattern match (`%` = anything) |
| `COUNT(*)`, `SUM()`, `AVG()`, `MIN()`, `MAX()` | summarise rows |
| `GROUP BY category` | one summary row per category |
| `JOIN books ON books.author_id = authors.id` | combine related tables |

### 4. Update and delete

```python
cur = conn.execute("UPDATE products SET price = ? WHERE name = ?", (17.99, "Mouse"))
print(cur.rowcount)        # how many rows changed
conn.execute("DELETE FROM products WHERE price > ?", (1000,))
conn.commit()
```

> ⚠️ An `UPDATE` or `DELETE` **without `WHERE`** changes **every row**.

### 5. SQL injection: the most important rule today

```python
name = input("Username: ")       # attacker types:  nobody' OR '1'='1

# ❌ NEVER: the input becomes part of the SQL code
conn.execute(f"SELECT * FROM users WHERE username = '{name}'")
#    -> SELECT * FROM users WHERE username = 'nobody' OR '1'='1'   (returns everyone!)

# ✅ ALWAYS: the input is sent separately, as data
conn.execute("SELECT * FROM users WHERE username = ?", (name,))
```

SQL injection is one of the most common security holes on the web. Placeholders prevent
it completely, for **values**. Table and column names can't be placeholders. Pick those
from a fixed allow-list.

### 6. Transactions: all or nothing

Moving money means subtracting from one account **and** adding to another. If the program
crashes halfway, money vanishes. A **transaction** groups statements so they *all* happen
or *none* do:

```python
with conn:     # commits if the block succeeds, rolls back if an exception escapes
    conn.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (30, 1))
    conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (30, 2))
```

> `with conn:` manages the **transaction**, not the connection. It does **not** close it.
> Call `conn.close()` or use `contextlib.closing(sqlite3.connect(...))`.

### 7. Rows by column name

```python
conn.row_factory = sqlite3.Row
row = conn.execute("SELECT * FROM products").fetchone()
row["name"], row["price"], dict(row)
```

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| Forgetting `conn.commit()` | Changes vanish when the program ends | Commit, or use `with conn:` |
| Building SQL with f-strings / `+` | SQL injection, and errors on names like `O'Brien` | Always use `?` / `:name` placeholders |
| `execute("... WHERE id = ?", 5)` | `ProgrammingError` / `ValueError`: parameters must be a sequence | `(5,)`, a tuple with a trailing comma |
| Thinking `with conn:` closes the DB | Connections leak; file stays locked on Windows | `conn.close()` or `contextlib.closing` |
| `UPDATE`/`DELETE` without `WHERE` | Every row is changed or deleted | Write the `WHERE` first, test with a `SELECT` |
| Expecting foreign keys to be enforced | Orphan rows are allowed silently | `PRAGMA foreign_keys = ON` on every connection |
| Sharing one connection between threads | `ProgrammingError: SQLite objects created in a thread...` | One connection per thread |

---

## 🧠 Pro Corner

**How `sqlite3` handles transactions.** In Python ≤ 3.11 (and by default in 3.12+, where
`autocommit=LEGACY_TRANSACTION_CONTROL`), the module implicitly issues `BEGIN` before
`INSERT`/`UPDATE`/`DELETE` and waits for you to `commit()`. Python 3.12 added
`sqlite3.connect(..., autocommit=False)` for PEP 249-compliant behaviour, which is
recommended for new code that targets 3.12+.

**Indexes and query plans.** Without an index, `WHERE user_id = 42` **scans** every row
(O(n)). With `CREATE INDEX idx ON events(user_id)`, SQLite **searches** a B-tree
(O(log n)). Check with `EXPLAIN QUERY PLAN SELECT ...`. Composite indexes follow the
*leftmost prefix* rule: an index on `(a, b)` helps `WHERE a = ?` and `WHERE a = ? AND b = ?`,
but not `WHERE b = ?`.

**Type affinity.** SQLite is dynamically typed: a column declared `INTEGER` will happily
store `'abc'`. Use `CHECK` constraints or `STRICT` tables (`CREATE TABLE t (...) STRICT`,
SQLite 3.37+) when you need real type enforcement.

**Concurrency.** SQLite allows many readers but **one writer** at a time. Enable
**WAL mode** (`PRAGMA journal_mode = WAL`) so readers don't block the writer, and set
`timeout=` in `connect()` to wait for locks instead of failing with
`database is locked`. For many concurrent writers (a busy web app), use PostgreSQL.

**Dates.** Python 3.12 deprecated the default `datetime` adapters. Store ISO-8601 strings
(`dt.isoformat()`): they sort correctly and are readable. Or register your own adapters
with `sqlite3.register_adapter` / `register_converter`.

**Speed tips.** Wrap bulk inserts in one transaction (thousands of times faster than
committing each row). Use `executemany`, and pass generators to stream data.
`PRAGMA synchronous = NORMAL` with WAL is a common, safe speed-up.

**Beyond raw SQL.** SQLAlchemy (Core and ORM), Django ORM and Peewee map tables to
classes. Raw SQL knowledge still matters: it's how you debug slow ORM queries.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

Every test builds a fresh in-memory database, so you can run it as often as you like.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Create a table | 🟢 |
| 2 | Insert a row and return its id | 🟢 |
| 3 | Query with `WHERE` and `ORDER BY` | 🟢 |
| 4 | Update and count changed rows | 🟢 |
| 5 | Log in safely (no SQL injection) | 🟡 |
| 6 | Bank transfer in a transaction | 🟡 |
| 7 | Top authors report with `JOIN` + `GROUP BY` | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What is SQL injection, and how do you prevent it?</b></summary>

An attack where user input is concatenated into a SQL string and changes the query's
meaning (`' OR '1'='1`, `'; DROP TABLE users; --`). Prevent it with parameterised
queries (`?` / `:name` placeholders), which send values separately from the SQL. Validate
identifiers (table/column names) against an allow-list, since they can't be parameterised.
</details>

<details>
<summary><b>Q2. What does ACID mean?</b></summary>

**Atomicity** (all or nothing), **Consistency** (constraints always hold),
**Isolation** (concurrent transactions don't see each other's partial work),
**Durability** (committed data survives crashes). SQLite is fully ACID.
</details>

<details>
<summary><b>Q3. When would you add an index? What's the cost?</b></summary>

On columns used often in `WHERE`, `JOIN`, `ORDER BY` or `GROUP BY`, especially on large
tables. It turns full scans into B-tree lookups. The costs: extra disk space and slower
`INSERT`/`UPDATE`/`DELETE`, because every index must be updated too.
</details>

<details>
<summary><b>Q4. When is SQLite the wrong choice?</b></summary>

When many clients must **write** concurrently over a network (busy web backends), or you
need users and permissions, replication, or very large multi-terabyte datasets. Then a
client/server database like PostgreSQL or MySQL fits better. For apps, tools, tests,
embedded devices and moderate-traffic sites, SQLite is excellent.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment
- [ ] I can create a table and insert, select, update and delete rows
- [ ] I ALWAYS use placeholders and can explain SQL injection
- [ ] I can use `with conn:` for a transaction and remember to close connections
- [ ] I can write a `JOIN` with `GROUP BY`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I solved the 🔴 challenge and checked a query plan with `EXPLAIN QUERY PLAN`

---

## 📚 Further reading

- [`sqlite3` - DB-API 2.0 interface for SQLite](https://docs.python.org/3/library/sqlite3.html)
- [SQLite tutorial in the sqlite3 docs](https://docs.python.org/3/library/sqlite3.html#tutorial)
- [SQLite - SQL language reference](https://www.sqlite.org/lang.html)
- [SQLite - Query planning](https://www.sqlite.org/queryplanner.html)
- [PEP 249 - Python Database API Specification v2.0](https://peps.python.org/pep-0249/)
- [OWASP - SQL injection prevention cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)

---

[⬅️ Day 46](../Day-46-HTTP-and-APIs/README.md) · [🏠 Course Home](../README.md) · [Day 48 ➡️](../Day-48-Automation-and-CLI-Tools/README.md)
