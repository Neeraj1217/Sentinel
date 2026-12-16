import pandas as pd
df=pd.read_csv("data/titanic.csv")

print(df.shape)
print(df.dtypes)
df.info()
print(df.describe())
print(df.head())