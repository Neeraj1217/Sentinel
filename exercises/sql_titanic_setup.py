import pandas as pd
import sqlite3
df=pd.read_csv("data/titanic.csv")
with sqlite3.connect("data/sample.db") as conn:
    df.to_sql("titanic",conn,if_exists="replace", index=False)
    print(conn.execute("SELECT COUNT(*) FROM titanic").fetchone())

