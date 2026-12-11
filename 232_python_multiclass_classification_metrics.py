"""232: Evaluate multiclass classification using several averaging methods.
Install: pip install scikit-learn pandas matplotlib
"""
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix, ConfusionMatrixDisplay,
    accuracy_score, precision_score, recall_score, f1_score)

def main():
    d = load_wine()
    Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.25, stratify=d.target, random_state=42)
    model = RandomForestClassifier(n_estimators=150, random_state=42).fit(Xtr, ytr)
    pred = model.predict(Xte)
    print("Accuracy:", round(accuracy_score(yte, pred), 4))
    for average in ["micro", "macro", "weighted"]:
        print(average, "precision:", round(precision_score(yte, pred, average=average), 4),
              "recall:", round(recall_score(yte, pred, average=average), 4),
              "F1:", round(f1_score(yte, pred, average=average), 4))
    print(classification_report(yte, pred, target_names=d.target_names, zero_division=0))
    matrix = confusion_matrix(yte, pred)
    ConfusionMatrixDisplay(matrix, display_labels=d.target_names).plot()
    plt.tight_layout()
    plt.savefig("multiclass_confusion_matrix.png", dpi=150)
    plt.show()
    pd.DataFrame(matrix, index=d.target_names, columns=d.target_names).to_csv("multiclass_confusion_matrix.csv")

if __name__ == "__main__":
    main()
