# 288 - ML Threshold Confusion Report
import pandas as pd
from sklearn.metrics import confusion_matrix, precision_score, recall_score, f1_score

y_true = [0, 0, 1, 1, 0, 1, 0, 1]
probabilities = [0.10, 0.35, 0.80, 0.65, 0.45, 0.90, 0.20, 0.55]
rows = []
for threshold in [0.30, 0.50, 0.70]:
    pred = [int(value >= threshold) for value in probabilities]
    tn, fp, fn, tp = confusion_matrix(y_true, pred, labels=[0, 1]).ravel()
    rows.append({"threshold": threshold, "TN": tn, "FP": fp, "FN": fn, "TP": tp,
                 "precision": precision_score(y_true, pred, zero_division=0),
                 "recall": recall_score(y_true, pred, zero_division=0),
                 "f1": f1_score(y_true, pred, zero_division=0)})
print(pd.DataFrame(rows).round(3).to_string(index=False))
print("\nSelect thresholds according to the impact of false positives and false negatives.")
