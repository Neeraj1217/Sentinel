import pandas as pd
ident=pd.read_csv("data/train_identity.csv")
print(ident.shape)
print(ident["TransactionID"].is_unique)
print(ident.columns.tolist()[:10])


trans=pd.read_csv("data/train_transaction.csv",usecols=["TransactionID","isFraud","TransactionDT"])
merged=trans.merge(ident,on="TransactionID",how="left", indicator=True)
print(len(trans),len(merged))
print(merged["_merge"].value_counts())

print(merged.groupby("_merge", observed=True)["isFraud"].mean())