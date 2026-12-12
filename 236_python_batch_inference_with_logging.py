"""236: Validate a CSV, run batch predictions, and log the scoring operation.
Install: pip install scikit-learn pandas joblib
"""
from pathlib import Path
import logging
import joblib
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

MODEL = Path("iris_batch_model.joblib")
INPUT = Path("iris_new_records.csv")
OUTPUT = Path("iris_batch_predictions.csv")
FEATURES = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
logging.basicConfig(filename="batch_inference.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")

def train_model():
    data = load_iris(as_frame=True)
    X = data.data.copy()
    X.columns = FEATURES
    Xtr, Xte, ytr, yte = train_test_split(X, data.target, test_size=.2,
                                          stratify=data.target, random_state=42)
    clf = RandomForestClassifier(n_estimators=120, random_state=42).fit(Xtr, ytr)
    logging.info("Trained model; validation accuracy %.4f", accuracy_score(yte, clf.predict(Xte)))
    joblib.dump({"model": clf, "class_names": list(data.target_names)}, MODEL)
    return clf, list(data.target_names)

def score_csv(clf, class_names):
    if not INPUT.exists():
        raise FileNotFoundError(f"Create {INPUT} with columns: {FEATURES}")
    frame = pd.read_csv(INPUT)
    missing = [c for c in FEATURES if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    X = frame[FEATURES].apply(pd.to_numeric, errors="coerce")
    if X.isna().any().any():
        raise ValueError("CSV contains missing or non-numeric feature values.")
    pred = clf.predict(X)
    out = frame.copy()
    out["predicted_class_id"] = pred
    out["predicted_class"] = [class_names[i] for i in pred]
    out["confidence"] = clf.predict_proba(X).max(axis=1)
    out.to_csv(OUTPUT, index=False)
    logging.info("Scored %d records into %s", len(out), OUTPUT)
    print(f"Scored {len(out)} rows; saved {OUTPUT}")

def main():
    if MODEL.exists():
        saved = joblib.load(MODEL)
        clf, names = saved["model"], saved["class_names"]
    else:
        clf, names = train_model()
    score_csv(clf, names)

if __name__ == "__main__":
    main()
