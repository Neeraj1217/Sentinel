import sqlite3
with sqlite3.connect("data/sample.db") as conn:
    print(conn.execute("PRAGMA table_info(transactions)").fetchall())
    print(conn.execute("SELECT COUNT(*) FROM transactions").fetchone())