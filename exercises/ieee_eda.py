import pandas as pd
df=pd.read_csv("data/train_transaction.csv", usecols=["TransactionID","isFraud","TransactionDT"])
print(df.shape)
print(df.head())
print(df.memory_usage(deep=True).sum()/(1024**2),"MB")

total=len(df)
fraud=(df["isFraud"]==1).sum()
legitimate=(df["isFraud"]==0).sum()
fraud_rate=df["isFraud"].mean()
print("Total transactions:", total)
print("Fraudulent transactions:", fraud)
print("Legitimate transactions:", legitimate)
print("Fraud rate:", fraud_rate)
print("Fraud percentage:", fraud_rate * 100)

print(df["isFraud"].value_counts())

print("\nNormalized distribution:")
print(df["isFraud"].value_counts(normalize=True))

print("\nFraud distribution:")
print(df.groupby("isFraud")["TransactionID"].count())

print(df["TransactionDT"].describe())
print("Minimum:", df["TransactionDT"].min())
print("Maximum:", df["TransactionDT"].max())

print("Duration in days:",
      (df["TransactionDT"].max() - df["TransactionDT"].min()) / 86400)


df["day"] = df["TransactionDT"] // 86400

print(df["day"].describe())
print(df["day"].nunique())

daily_transactions = df.groupby("day").size()

print("\nDaily transaction statistics:")
print(daily_transactions.describe())

print("\nLowest transaction volume:")
print(daily_transactions.idxmin(), daily_transactions.min())

print("\nHighest transaction volume:")
print(daily_transactions.idxmax(), daily_transactions.max())


daily_fraud = df.groupby("day").agg(
    total_transactions=("isFraud", "size"),
    fraudulent_transactions=("isFraud", "sum"),
    fraud_rate=("isFraud", "mean")
)

daily_fraud["fraud_rate"] *= 100

print(daily_fraud.describe())

print("\nHighest fraud percentage:")
print(daily_fraud["fraud_rate"].idxmax(),
      daily_fraud["fraud_rate"].max())

print("\nLowest fraud percentage:")
print(daily_fraud["fraud_rate"].idxmin(),
      daily_fraud["fraud_rate"].min())

print("\nSelected days:")
print(daily_fraud.loc[[22, 25, 59]])

import matplotlib.pyplot as plt

# # Daily transaction volume
# plt.figure(figsize=(12, 5))
# plt.plot(daily_transactions.index, daily_transactions.values)
# plt.title("Daily Transaction Volume")
# plt.xlabel("Day")
# plt.ylabel("Number of Transactions")
# plt.grid(True)
# plt.tight_layout()
# plt.show()


# # Daily fraud percentage
# plt.figure(figsize=(12, 5))
# plt.plot(daily_fraud.index, daily_fraud["fraud_rate"])
# plt.title("Daily Fraud Rate")
# plt.xlabel("Day")
# plt.ylabel("Fraud Percentage (%)")
# plt.grid(True)
# plt.tight_layout()
# plt.show()


correlation = daily_transactions.corr(
    daily_fraud["fraud_rate"]
)

print("Daily transaction volume vs fraud rate correlation:",
      correlation)


print("Unique days:", df["day"].nunique())
print("First day:", df["day"].min())
print("Last day:", df["day"].max())
from ml.split import time_based_split

train_df, val_df, test_df = time_based_split(df)

print("\nPartition shapes:")
print("Train:", train_df.shape)
print("Validation:", val_df.shape)
print("Test:", test_df.shape)

print("\nTotal rows:", len(train_df) + len(val_df) + len(test_df))

print("\nFraud rates:")
print("Train:", train_df["isFraud"].mean() * 100)
print("Validation:", val_df["isFraud"].mean() * 100)
print("Test:", test_df["isFraud"].mean() * 100)

print("\nDate boundaries:")

print("Train:", train_df["TransactionDT"].min(),
      "-", train_df["TransactionDT"].max())

print("Validation:", val_df["TransactionDT"].min(),
      "-", val_df["TransactionDT"].max())

print("Test:", test_df["TransactionDT"].min(),
      "-", test_df["TransactionDT"].max())