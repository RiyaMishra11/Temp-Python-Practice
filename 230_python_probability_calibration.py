"""230: Probability calibration for binary classifiers.
Install: pip install scikit-learn pandas matplotlib
"""
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV, CalibrationDisplay
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score

def main():
    d = load_breast_cancer()
    Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.25, stratify=d.target, random_state=42)
    models = {
        "Raw Random Forest": RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1),
        "Calibrated Random Forest": CalibratedClassifierCV(
            estimator=RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1),
            method="isotonic", cv=5)
    }
    rows = []
    fig, ax = plt.subplots()
    for name, model in models.items():
        model.fit(Xtr, ytr)
        prob = model.predict_proba(Xte)[:, 1]
        rows.append({"model": name, "brier": brier_score_loss(yte, prob),
                     "log_loss": log_loss(yte, prob), "roc_auc": roc_auc_score(yte, prob)})
        CalibrationDisplay.from_predictions(yte, prob, n_bins=10, name=name, ax=ax)
    ax.set_title("Probability Calibration")
    fig.tight_layout()
    fig.savefig("probability_calibration.png", dpi=150)
    plt.show()
    result = pd.DataFrame(rows)
    print(result.to_string(index=False))
    result.to_csv("probability_calibration_metrics.csv", index=False)

if __name__ == "__main__":
    main()
