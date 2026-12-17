import pandas as pd
df =pd.read_csv("data/titanic.csv")
# Prediction before running: Which class survived most?
# Pclass 1 (1st Class) likely had the highest survival rate due to priority access to lifeboats and upper-deck cabin locations.

# average age of the passenger:
print("Average age: ", df["Age"].mean())

# how many male and female passengers were on board:
print("Gender counts: ",df["Sex"].value_counts())

# how many passengers were older than 60:
print("Passengers Older than 60: ", len(df[df["Age"]>60]))

# how many missing values exist in each col:
print("Missing values in each col: ", df.isna().sum())

# survival per class:
print("Survival per class: ", df.groupby("Pclass")["Survived"].mean())

class_names = pd.DataFrame({
    "Pclass":[1, 2, 3],
    "class_name": ["First", "Second", "Third"]
})
print("\n6. Merged DataFrame (first 5 rows):\n", df.merge(class_names, on="Pclass")[["Name", "Pclass", "class_name"]].head())