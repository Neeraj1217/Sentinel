import pandas as pd
import math

def time_based_split(df:pd.DataFrame, train_frac:float=0.70, val_frac:float=0.15,test_frac:float=0.15)->tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    if "TransactionDT" not in df.columns:
        raise ValueError("DataFrame must contain  a 'TransactionDT' column")
    if df["TransactionDT"].isna().any():
        raise ValueError("'TransactionDT' contains missing values")
    if not math.isclose(train_frac+val_frac+test_frac,1.0):
        raise ValueError("Train, validation and test proportions must sum to 1.0")
    if train_frac<=0 or val_frac<=0 or test_frac<=0:
        raise ValueError("All the proportions must be greater than 0")

    days=df["TransactionDT"]//86400
    unique_days=sorted(days.unique())
    n_days=len(unique_days)
    train_days=int(n_days*train_frac)
    val_days=int(n_days*val_frac)
    test_days=n_days-train_days-val_days
    if min(train_days, val_days, test_days) < 1:
        raise ValueError("Not enough distinct days for the requested split proportions")
    train_end = unique_days[train_days - 1]
    val_end = unique_days[train_days + val_days - 1]
    train_mask = days <= train_end

    val_mask = (days > train_end) & (days <= val_end)

    test_mask = days > val_end


    train_df=df.loc[train_mask].copy()
    val_df=df.loc[val_mask].copy()
    test_df=df.loc[test_mask].copy()
    return train_df, val_df, test_df