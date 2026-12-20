import sqlite3
import pandas as pd
cols_to_keep = [
    "TransactionID",
    "isFraud",
    "TransactionDT",
    "TransactionAmt",
    "ProductCD",
    "card1",
    "card4",
    "card6",
]
df=pd.read_csv("data/train_transaction.csv", nrows=1000, usecols=cols_to_keep)

cards_df = pd.DataFrame({
    "card4": ["visa", "mastercard", "discover", "american express"],
    "network_name": [
        "VisaNet Global",
        "Mastercard Core",
        "Discover Pulse",
        "Amex ExpressNet",
    ],
})

with sqlite3.connect("data/sample.db") as conn:
    df.to_sql("transactions", conn, if_exists="replace", index=False)
    cards_df.to_sql("cards", conn, if_exists="replace", index=False)