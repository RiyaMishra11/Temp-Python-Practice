"""227: Evaluate class imbalance with and without class weights.
Install: pip install scikit-learn pandas
"""
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, balanced_accuracy_score, average_precision_score, roc_auc_score

def main():
    X, y = make_classification(n_samples=6000, n_features=18, n_informative=7,
        n_redundant=4, weights=[0.94, 0.06], random_state=42)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.25, stratify=y, random_state=42)
    models = {
        "Default": RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1),
        "Class weighted": RandomForestClassifier(n_estimators=150, class_weight="balanced", random_state=42, n_jobs=-1)
    }
    rows = []
    for name, model in models.items():
        model.fit(Xtr, ytr)
        pred, prob = model.predict(Xte), model.predict_proba(Xte)[:, 1]
        print("\n", name, "\nConfusion matrix:\n", confusion_matrix(yte, pred))
        print(classification_report(yte, pred, zero_division=0))
        rows.append({"model":name, "balanced_accuracy":balanced_accuracy_score(yte,pred),
                     "average_precision":average_precision_score(yte,prob), "roc_auc":roc_auc_score(yte,prob)})
    result = pd.DataFrame(rows).sort_values("average_precision", ascending=False)
    print(result.to_string(index=False))
    result.to_csv("imbalanced_classification_results.csv", index=False)
    print("For rare classes, do not rely on accuracy alone.")

if __name__ == "__main__":
    main()
