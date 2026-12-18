import pandas as pd
import platform
import sys

# Environment
print("Python:", sys.version)
print("Pandas:", pd.__version__)
print("OS:", platform.platform())

# Load dataset
df = pd.read_csv("data/train_transaction.csv")

# Inspect integer columns
int_cols = df.select_dtypes(include=["int64"]).columns

print("\nInteger column ranges:")
print(df[int_cols].agg(["min", "max"]).T)

# Build optimized dtype mapping
dtype_map = {}

float_cols = df.select_dtypes(include=["float64"]).columns
int_cols = df.select_dtypes(include=["int64"]).columns

for col in float_cols:
    dtype_map[col] = "float32"

for col in int_cols:
    dtype_map[col] = "int32"

for col in ["card4", "card6", "ProductCD"]:
    dtype_map[col] = "category"

print("Columns to convert:", len(dtype_map))


# Reload dataset with optimized dtypes
optimized_df = pd.read_csv(
    "data/train_transaction.csv",
    dtype=dtype_map
)

# Measure optimized memory
optimized_memory = optimized_df.memory_usage(deep=True).sum() / 1024**2

print("\nOptimized shape:", optimized_df.shape)
print("Optimized memory:", optimized_memory, "MB")
print("\nOptimized dtype distribution:")
print(optimized_df.dtypes.value_counts())

print("Shape matches:", df.shape == optimized_df.shape)
print("Row count:", len(optimized_df))

import numpy as np

# Check fraud labels
print(
    "Fraud labels identical:",
    np.array_equal(
        df["isFraud"].to_numpy(),
        optimized_df["isFraud"].to_numpy()
    )
)

# Check categorical columns
for col in ["card4", "card6", "ProductCD"]:
    original = df[col].astype("string")
    optimized = optimized_df[col].astype("string")

    print(
        col,
        "Values identical:", original.equals(optimized)
    )


float_cols = df.select_dtypes(include=["float64"]).columns

float_errors = (
    df[float_cols] -
    optimized_df[float_cols].astype("float64")
).abs()

print("\nTop 10 columns by maximum absolute precision error:")
print(float_errors.max().sort_values(ascending=False).head(10))