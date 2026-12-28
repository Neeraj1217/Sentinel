import pandas as pd
trans=pd.read_csv("data/train_transaction.csv")
ident=pd.read_csv("data/train_identity.csv")
merged=trans.merge(ident,on="TransactionID", how="left")
print(merged.shape)
missing=merged.isna().mean().sort_values(ascending=False)
print(missing.head(20))
print((missing==0).sum(),"columns have no missing values")
