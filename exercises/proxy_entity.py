import pandas as pd

cols = ["card1", "addr1", "P_emaildomain"]

df = pd.read_csv(
    "data/train_transaction.csv",
    usecols=cols + ["isFraud"]
)

print("Dataset shape:", df.shape)
print(df.head())
print("\nMissing values:")
print(df.isna().sum())

# Construct proxy entities
df["missing_count"] = df[cols].isna().sum(axis=1)

df[cols] = df[cols].fillna("MISSING").astype(str)
df["proxy"] = df[cols].agg("_".join, axis=1)

print("\nMissing component distribution:")
print(df["missing_count"].value_counts().sort_index())

# Proxy frequency analysis
proxy_counts = df["proxy"].value_counts()

total_unique = len(proxy_counts)
singleton_count = (proxy_counts == 1).sum()

print("\nTotal unique proxies:", total_unique)
print("Singleton proxies:", singleton_count)
print("Singleton percentage:", round(singleton_count / total_unique * 100, 2), "%")
print("Maximum proxy frequency:", proxy_counts.max())


# Analyze proxy groups
def analyze_proxy(name, subset):
    counts = subset["proxy"].value_counts()

    print(f"\n--- {name} ---")
    print("Transactions:", len(subset))
    print("Unique proxies:", len(counts))
    print("Singleton proxies:", (counts == 1).sum())
    print("Singleton percentage:", round((counts == 1).mean() * 100, 2), "%")
    print("Maximum frequency:", counts.max())


complete = df[df["missing_count"] == 0]
incomplete = df[df["missing_count"] > 0]

analyze_proxy("Complete", complete)
analyze_proxy("Incomplete", incomplete)


# Fraud rate analysis
def fraud_analysis(name, subset):
    fraud_count = subset["isFraud"].sum()
    fraud_rate = subset["isFraud"].mean() * 100

    print(f"\n--- {name} ---")
    print("Transactions:", len(subset))
    print("Fraudulent transactions:", fraud_count)
    print("Fraud rate:", round(fraud_rate, 4), "%")


fraud_analysis("Complete proxies", complete)
fraud_analysis("Incomplete proxies", incomplete)


# Singleton vs repeat proxies
df["proxy_frequency"] = df["proxy"].map(proxy_counts)

singleton_df = df[df["proxy_frequency"] == 1]
repeat_df = df[df["proxy_frequency"] > 1]

fraud_analysis("Singleton proxies", singleton_df)
fraud_analysis("Repeat proxies", repeat_df)


# Top 10 most frequent proxies
top_10 = proxy_counts.head(10)
top_10_df = df[df["proxy"].isin(top_10.index)]

top_10_results = top_10_df.groupby("proxy").agg(
    transactions=("isFraud", "size"),
    fraud_count=("isFraud", "sum"),
    fraud_rate=("isFraud", "mean")
)

top_10_results["fraud_rate"] *= 100

print("\n--- Top 10 proxies ---")
print(top_10_results.sort_values("transactions", ascending=False))

fraud_analysis("Combined top 10 proxies", top_10_df)


# Missingness among the top 100 proxies
top_100 = proxy_counts.head(100).index
top_100_missing = df.groupby("proxy")["missing_count"].first().loc[top_100]

incomplete_top_100 = (top_100_missing > 0).sum()

print("\n--- Top 100 proxy missingness ---")
print("Incomplete proxies:", incomplete_top_100)
print("Percentage:", round(incomplete_top_100 / len(top_100) * 100, 2), "%")