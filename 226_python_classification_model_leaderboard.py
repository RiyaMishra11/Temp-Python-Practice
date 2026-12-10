"""226: Compare classifiers with stratified cross-validation.
Install: pip install scikit-learn pandas
"""
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, ExtraTreesClassifier, HistGradientBoostingClassifier
from sklearn.svm import SVC

def main():
    d = load_breast_cancer()
    X, y = d.data, d.target
    cv = StratifiedKFold(5, shuffle=True, random_state=42)
    models = {
        "Logistic Regression": make_pipeline(SimpleImputer(), StandardScaler(), LogisticRegression(max_iter=2000)),
        "Random Forest": make_pipeline(SimpleImputer(), RandomForestClassifier(n_estimators=140, random_state=42)),
        "Extra Trees": make_pipeline(SimpleImputer(), ExtraTreesClassifier(n_estimators=140, random_state=42)),
        "Hist Gradient Boosting": make_pipeline(SimpleImputer(), HistGradientBoostingClassifier(random_state=42)),
        "SVC": make_pipeline(SimpleImputer(), StandardScaler(), SVC())
    }
    metrics = {"accuracy":"accuracy", "precision":"precision", "recall":"recall", "f1":"f1", "roc_auc":"roc_auc"}
    rows = []
    for name, model in models.items():
        result = cross_validate(model, X, y, cv=cv, scoring=metrics, n_jobs=-1)
        rows.append({"model":name, **{m:result["test_"+m].mean() for m in metrics}})
    board = pd.DataFrame(rows).sort_values("roc_auc", ascending=False)
    print(board.to_string(index=False, float_format=lambda v:f"{v:.4f}"))
    board.to_csv("classification_model_leaderboard.csv", index=False)

if __name__ == "__main__":
    main()
