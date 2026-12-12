"""237: Monitor classification metrics across labeled data batches.
Install: pip install scikit-learn pandas
"""
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.model_selection import train_test_split

def evaluate(model, X, y, batch, f1_limit=.90):
    pred = model.predict(X)
    score = f1_score(y, pred, zero_division=0)
    return {"batch": batch, "rows": len(y),
            "accuracy": accuracy_score(y, pred),
            "precision": precision_score(y, pred, zero_division=0),
            "recall": recall_score(y, pred, zero_division=0),
            "f1": score, "status": "CHECK_MODEL" if score < f1_limit else "OK"}

def main():
    data = load_breast_cancer(as_frame=True)
    Xtr, Xrest, ytr, yrest = train_test_split(data.data, data.target, test_size=.4,
                                               stratify=data.target, random_state=42)
    model = RandomForestClassifier(n_estimators=150, random_state=42).fit(Xtr, ytr)
    cut = len(Xrest) // 2
    rows = [
        evaluate(model, Xrest.iloc[:cut], yrest.iloc[:cut], "batch_1"),
        evaluate(model, Xrest.iloc[cut:], yrest.iloc[cut:], "batch_2")
    ]
    report = pd.DataFrame(rows)
    print(report.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
    report.to_csv("classification_performance_monitor.csv", index=False)
    if (report.status == "CHECK_MODEL").any():
        print("Alert: a monitored batch is below the F1 threshold.")
    else:
        print("All batches meet the configured F1 threshold.")
    print("Production note: monitor real labeled batches and set thresholds with domain experts.")

if __name__ == "__main__":
    main()
