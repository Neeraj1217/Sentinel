import sqlite3
with sqlite3.connect("data/sample.db") as conn:
    print(conn.execute("SELECT AVG(Age) FROM titanic").fetchone()[0])
    print(conn.execute("SELECT Sex, COUNT(*) FROM titanic GROUP BY Sex").fetchall())
    print(conn.execute("SELECT AVG(Survived) FROM titanic GROUP BY Pclass").fetchall())
    print(conn.execute("SELECT COUNT(*) FROM titanic WHERE Age>60").fetchone()[0]==conn.execute("SELECT COUNT(AGE) FROM titanic WHERE AGE>60").fetchone()[0])

    conn.executescript("""
        DROP TABLE IF EXISTS classes;
        CREATE TABLE classes (
            Pclass INTEGER PRIMARY KEY,
            class_name TEXT
        );
        INSERT INTO classes (Pclass, class_name) VALUES
            (1, 'First Class'),
            (2, 'Second Class'),
            (3, 'Third Class');
    """)

    rows = conn.execute("""
        SELECT c.class_name, COUNT(*)
        FROM titanic t
        JOIN classes c ON t.Pclass = c.Pclass
        GROUP BY c.Pclass, c.class_name
        ORDER BY c.Pclass
    """).fetchall()
    print(rows)

    print(conn.execute("SELECT PassengerId, Pclass, Fare," \
    "ROW_NUMBER() OVER (PARTITION BY Pclass ORDER BY Fare DESC) AS rank_in_class FROM titanic LIMIT 10").fetchall())

    print(conn.execute("DROP INDEX IF EXISTS idx_pclass").fetchall())
    print(conn.execute("EXPLAIN QUERY PLAN SELECT * FROM titanic WHERE Pclass = 1").fetchall())
    conn.execute("CREATE INDEX idx_pclass ON titanic(Pclass)")
    print(conn.execute("EXPLAIN QUERY PLAN SELECT * FROM titanic WHERE Pclass = 1").fetchall())