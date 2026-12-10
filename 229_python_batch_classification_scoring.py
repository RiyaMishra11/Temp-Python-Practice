"""229: Load a trained classifier and score new records from a CSV.
Install: pip install scikit-learn pandas joblib
"""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

MODEL_FILE = Path("classification_batch_model.joblib")
INPUT_FILE = Path("new_classification_records.csv")
OUTPUT_FILE = Path("classification_predictions.csv")

def train_and_save():
    data = load_breast_cancer(as_frame=True)
    X, y = data.data, data.target
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, stratify=y, random_state=42)
    model = make_pipeline(SimpleImputer(strategy="median"),
        RandomForestClassifier(n_estimators=140, random_state=42, n_jobs=-1))
    model.fit(Xtr, ytr)
    print("Validation accuracy:", round(accuracy_score(yte, model.predict(Xte)), 4))
    joblib.dump({"model":model, "columns":list(X.columns)}, MODEL_FILE)
    return model, list(X.columns)

def score_csv(model, columns):
    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Create {INPUT_FILE} with feature columns: {columns}")
    frame = pd.read_csv(INPUT_FILE)
    missing = [c for c in columns if c not in frame.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    features = frame[columns].apply(pd.to_numeric, errors="coerce")
    if features.isna().all(axis=1).any():
        raise ValueError("A row has no usable numeric values.")
    output = frame.copy()
    output["predicted_class"] = model.predict(features)
    output["positive_probability"] = model.predict_proba(features)[:, 1]
    output.to_csv(OUTPUT_FILE, index=False)
    print(f"Scored {len(output)} rows; saved {OUTPUT_FILE}")

def main():
    if MODEL_FILE.exists():
        saved = joblib.load(MODEL_FILE)
        model, columns = saved["model"], saved["columns"]
    else:
        model, columns = train_and_save()
    score_csv(model, columns)

if __name__ == "__main__":
    main()
