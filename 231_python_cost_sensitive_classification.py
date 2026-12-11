"""231: Compare thresholds using false-positive and false-negative costs.
Install: pip install scikit-learn numpy
"""
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report

def total_cost(y_true, y_pred, fp_cost, fn_cost):
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred, labels=[0, 1]).ravel()
    return fp * fp_cost + fn * fn_cost

def main():
    d = load_breast_cancer()
    Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.25, stratify=d.target, random_state=42)
    model = RandomForestClassifier(n_estimators=160, random_state=42, n_jobs=-1).fit(Xtr, ytr)
    probabilities = model.predict_proba(Xte)[:, 1]
    fp_cost, fn_cost = 2.0, 5.0  # Illustrative costs; replace for a real use case.
    candidates = [(total_cost(yte, (probabilities >= t).astype(int), fp_cost, fn_cost), t)
                  for t in np.linspace(.05, .95, 91)]
    cost, threshold = min(candidates)
    pred = (probabilities >= threshold).astype(int)
    print(f"Threshold: {threshold:.2f}; illustrative cost: {cost:.1f}")
    print("Confusion matrix:\n", confusion_matrix(yte, pred))
    print(classification_report(yte, pred, zero_division=0))
    print("For rigorous evaluation, select the threshold on validation data, not the final test set.")

if __name__ == "__main__":
    main()
