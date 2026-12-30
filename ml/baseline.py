import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    precision_recall_curve
)
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
features=["TransactionAmt","C1","C2","C5","C6"]
df=pd.read_csv("data/train_transaction.csv",usecols=["TransactionID","TransactionDT","isFraud"]+features)
from ml.split import time_based_split
train_df, val_df, test_df = time_based_split(df)

xtrain=train_df[features]
ytrain=train_df["isFraud"]

xval=val_df[features]
yval=val_df["isFraud"]

model=Pipeline([
    ("scaler", StandardScaler()),
    ("classifier",LogisticRegression(max_iter=1000))
])
model.fit(xtrain, ytrain)
y_pred = model.predict(xval)
y_prob = model.predict_proba(xval)[:, 1]

accuracy = accuracy_score(yval, y_pred)
pr_auc = average_precision_score(yval, y_prob)
baseline_accuracy = (yval == 0).mean()
precision, recall, thresholds = precision_recall_curve(yval, y_prob)
valid_indices = precision[:-1] >= 0.50
if valid_indices.any():
    valid_recalls = recall[:-1][valid_indices]
    best_index = valid_recalls.argmax()


    recall_at_50 = recall[:-1][valid_indices][best_index]
    selected_precision = precision[:-1][valid_indices][best_index]
    selected_threshold = thresholds[valid_indices][best_index]
else:
    recall_at_50 = None
    selected_precision = None
    selected_threshold = None


print("\nTraining fraud distribution:")
print(ytrain.value_counts(normalize=True))
print("\nValidation fraud distribution:")
print(yval.value_counts(normalize=True))


print("Train:", train_df.shape)
print("Validation:", val_df.shape)
print("Test:", test_df.shape)


print("shape: ",df.shape)
print("\nMissing values: ")
print(df.isna().sum())
print("\n Feature statistics: ")
print(df[features].describe())

print("\n--- Validation Results ---")
print(f"Model accuracy: {accuracy:.4f}")
print(f"PR-AUC: {pr_auc:.4f}")
print(f"Recall at 50% precision: {recall_at_50}")
print(f"Always-negative accuracy: {baseline_accuracy:.4f}")
print(f"Selected threshold: {selected_threshold}")
print(f"Precision at selected threshold: {selected_precision}")