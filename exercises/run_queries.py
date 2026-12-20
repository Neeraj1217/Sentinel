import sqlite3
with sqlite3.connect("data/sample.db") as conn:
    count_res=conn.execute("SELECT COUNT(*) FROM transactions WHERE TransactionAmt>100").fetchone()
    print("TRANSACTION>100",count_res)

    top_5=conn.execute("SELECT TransactionAmt FROM transactions ORDER BY TransactionAmt DESC LIMIT 5").fetchall()
    print("Top 5 largest elements: ")
    for i in top_5:
        print(i[0])

    trans_prodcd=conn.execute("SELECT ProductCD, COUNT(*) FROM transactions GROUP BY ProductCD").fetchall()
    average_amt=conn.execute("SELECT card4, AVG(TransactionAmt) FROM transactions GROUP BY card4").fetchall()
    fraud_overall=conn.execute("SELECT AVG(isFraud) FROM transactions").fetchone()[0]
    fraud_percd=conn.execute("SELECT ProductCD, AVG(isFraud) FROM transactions GROUP BY ProductCD").fetchall()

    print(trans_prodcd)
    print(average_amt)
    print(fraud_overall)
    print(fraud_percd)

    print(conn.execute("SELECT card4, COUNT(*) FROM transactions GROUP BY card4 HAVING COUNT(*) > 50").fetchall())
    print(conn.execute("SELECT c.network_name, COUNT(*) FROM transactions t JOIN cards c ON t.card4 = c.card4 GROUP BY c.network_name").fetchall())