import pandas as pd
cols=["card1","addr1","P_emaildomain"]
df=pd.read_csv("data/train_transaction.csv", usecols=cols)
print(df.shape)
print(df.head())
print(df.isna().sum())

df["missing_count"] = df[cols].isna().sum(axis=1)
df = df.fillna("MISSING")
df[cols] = df[cols].astype(str)
df["proxy"] = df[cols].agg("_".join, axis=1)
print(df[["proxy", "missing_count"]].head(10))
print(df["missing_count"].value_counts().sort_index())

proxy_counts = df["proxy"].value_counts()
print(df["proxy"].nunique())
singleton=(proxy_counts==1).sum()
print("Singletons: ",singleton)
total_unique = df["proxy"].nunique()

singleton_percentage = (singleton / total_unique) * 100

print("Singleton percentage:", singleton_percentage) 
print("Maximum proxy frequency:", proxy_counts.max())

complete = df[df["missing_count"] == 0]
incomplete = df[df["missing_count"] > 0]

complete_counts = complete["proxy"].value_counts()
incomplete_counts = incomplete["proxy"].value_counts()

def analyze_proxy(name, subset, counts):
    total_transactions = len(subset)
    unique_proxies = len(counts)
    singleton_proxies = (counts == 1).sum()
    singleton_percentage = (singleton_proxies / unique_proxies) * 100
    max_frequency = counts.max()

    print(f"\n--- {name} ---")
    print("Transactions:", total_transactions)
    print("Unique proxies:", unique_proxies)
    print("Singleton proxies:", singleton_proxies)
    print("Singleton percentage:", round(singleton_percentage, 2), "%")
    print("Maximum frequency:", max_frequency)


analyze_proxy("Complete", complete, complete_counts)
analyze_proxy("Incomplete", incomplete, incomplete_counts)

# print(proxy_counts.head(10))
top_10 = proxy_counts.head(10)

proxy_missing = df.groupby("proxy")["missing_count"].first()

print(proxy_missing.loc[top_10.index])

top_100 = proxy_counts.head(100)

top_100_missing = proxy_missing.loc[top_100.index]

incomplete_top_100 = (top_100_missing > 0).sum()

print("Incomplete proxies in top 100:", incomplete_top_100)
print("Percentage:", incomplete_top_100 / len(top_100) * 100)