"""225: A reusable, validated prediction function around a saved pipeline.
Install: pip install scikit-learn pandas joblib
"""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

MODEL_PATH = Path("housing_regression_pipeline.joblib")
FEATURES = ["MedInc", "HouseAge", "AveRooms", "AveBedrms",
            "Population", "AveOccup", "Latitude", "Longitude"]

def train_and_save():
    data = fetch_california_housing(as_frame=True)
    X, y = data.data[FEATURES], data.target
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = make_pipeline(SimpleImputer(strategy="median"),
        RandomForestRegressor(n_estimators=120, random_state=42, n_jobs=-1))
    model.fit(X_train, y_train)
    print("Validation MAE:", mean_absolute_error(y_test, model.predict(X_test)))
    joblib.dump(model, MODEL_PATH)
    return model

def predict_records(model, records):
    frame = pd.DataFrame(records)
    missing = sorted(set(FEATURES) - set(frame.columns))
    extra = sorted(set(frame.columns) - set(FEATURES))
    if missing:
        raise ValueError(f"Missing features: {missing}")
    if extra:
        raise ValueError(f"Unexpected features: {extra}")
    frame = frame[FEATURES].apply(pd.to_numeric, errors="coerce")
    if frame.isna().all(axis=1).any():
        raise ValueError("A record contains no usable numeric values.")
    return model.predict(frame)

def main():
    model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else train_and_save()
    sample = {"MedInc": 5.2, "HouseAge": 20, "AveRooms": 6.0, "AveBedrms": 1.1,
              "Population": 800, "AveOccup": 3.0, "Latitude": 34.05, "Longitude": -118.25}
    print("Prediction:", predict_records(model, [sample])[0])

if __name__ == "__main__":
    main()
