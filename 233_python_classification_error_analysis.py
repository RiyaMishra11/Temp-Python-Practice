"""233: Inspect false positives, false negatives, and incorrect predictions.
Install: pip install scikit-learn pandas
"""
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

def main():
    d = load_breast_cancer(as_frame=True)
    Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.25, stratify=d.target, random_state=42)
    model = RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1).fit(Xtr, ytr)
    pred = model.predict(Xte)
    prob = model.predict_proba(Xte)[:, 1]
    print(classification_report(yte, pred, target_names=d.target_names, zero_division=0))
    report = Xte.copy()
    report["actual"] = yte
    report["predicted"] = pred
    report["positive_probability"] = prob
    report["error_type"] = "correct"
    report.loc[(report.actual == 0) & (report.predicted == 1), "error_type"] = "false_positive"
    report.loc[(report.actual == 1) & (report.predicted == 0), "error_type"] = "false_negative"
    errors = report[report.error_type != "correct"]
    print("\nError counts:\n", errors.error_type.value_counts())
    print("\nSample errors:\n", errors.head(10).to_string())
    errors.to_csv("classification_misclassified_rows.csv", index=True)
    print("\nSaved classification_misclassified_rows.csv")

if __name__ == "__main__":
    main()
