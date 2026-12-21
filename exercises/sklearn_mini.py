from sklearn.datasets import load_breast_cancer
data=load_breast_cancer(as_frame=True)
df=data.frame
print(df.shape)
print(df["target"].value_counts())
# print(df.head)
# print(df["target"].head(20))

split = int(len(df) * 0.7)
train = df.iloc[:split]
test = df.iloc[split:]

print(len(train), len(test))
print(train["target"].mean())
print(test["target"].mean())



from sklearn.linear_model import LogisticRegression

X_train = train.drop(columns="target")
y_train = train["target"]
X_test = test.drop(columns="target")
y_test = test["target"]

model = LogisticRegression(max_iter=5000)
model.fit(X_train, y_train)
pred = model.predict(X_test)
print((pred == y_test).mean())


from sklearn.metrics import precision_score, recall_score, confusion_matrix

print(confusion_matrix(y_test, pred))
print("precision:", precision_score(y_test, pred))
print("recall:", recall_score(y_test, pred))


from sklearn.metrics import average_precision_score

probs = model.predict_proba(X_test)[:, 1]

ap = average_precision_score(y_test, probs)

print("Average Precision:", ap)