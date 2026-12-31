"""308 - ML Classification Error Segments
Review classification errors by a synthetic customer segment.
"""
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split

def main():
    X, y = make_classification(
        n_samples=800, n_features=8, n_informative=5,
        weights=[0.65, 0.35], random_state=42
    )
    df = pd.DataFrame(X, columns=[f"x{i}" for i in range(X.shape[1])])
    df["target"] = y
    df["segment"] = pd.qcut(df["x0"], q=4, labels=["A", "B", "C", "D"])
    train_idx, test_idx = train_test_split(
        df.index, test_size=0.25, random_state=42, stratify=df["target"]
    )
    train, test = df.loc[train_idx], df.loc[test_idx].copy()
    model = RandomForestClassifier(n_estimators=150, random_state=42)
    model.fit(train.drop(columns=["target", "segment"]), train["target"])
    test["prediction"] = model.predict(test.drop(columns=["target", "segment"]))
    test["correct"] = test["target"] == test["prediction"]
    summary = test.groupby("segment", observed=True).agg(
        rows=("target", "size"),
        accuracy=("correct", "mean"),
        errors=("correct", lambda s: (~s).sum())
    )
    print("Performance by segment")
    print(summary.assign(accuracy=summary["accuracy"].round(3)))
    print("\nOverall confusion matrix")
    print(confusion_matrix(test["target"], test["prediction"]))

if __name__ == "__main__":
    main()
