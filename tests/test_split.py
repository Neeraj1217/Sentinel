import pandas as pd
import pytest
from ml.split import time_based_split
def test_time_based_split_is_chronological():
        df = pd.DataFrame({
            "TransactionDT": [
                day * 86400 + offset
                for day in range(1, 21)
                for offset in (10, 20)
            ],
            "isFraud": [0] * 40
        })
        train_df, val_df, test_df = time_based_split(df)
        assert train_df["TransactionDT"].max() < val_df["TransactionDT"].min()
        assert val_df["TransactionDT"].max() < test_df["TransactionDT"].min()
        assert set(train_df["TransactionDT"] // 86400).isdisjoint(
            set(val_df["TransactionDT"] // 86400)
        )
        assert set(val_df["TransactionDT"] // 86400).isdisjoint(
            set(test_df["TransactionDT"] // 86400)
        )
        small_df = pd.DataFrame({
            "TransactionDT": [86400, 172800],
            "isFraud": [0, 1]
        })

        with pytest.raises(ValueError, match="Not enough distinct days"):
            time_based_split(small_df)