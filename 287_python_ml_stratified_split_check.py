# 287 - ML Stratified Train/Test Split Check
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({"feature": range(20), "target": [0] * 15 + [1] * 5})
X, y = df[["feature"]], df["target"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
print("Overall proportions:\n", y.value_counts(normalize=True).sort_index())
print("\nTrain proportions:\n", y_train.value_counts(normalize=True).sort_index())
print("\nTest proportions:\n", y_test.value_counts(normalize=True).sort_index())
print("\nStratification helps preserve class proportions across splits.")
