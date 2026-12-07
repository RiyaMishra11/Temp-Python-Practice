"""217 - Save and reload a regression pipeline. Install: scikit-learn joblib"""
from pathlib import Path
import joblib
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

d = fetch_california_housing()
Xtr, Xte, ytr, yte = train_test_split(d.data, d.target, test_size=.2, random_state=42)
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("regressor", RandomForestRegressor(n_estimators=100, min_samples_leaf=2, random_state=42, n_jobs=-1))
])
model.fit(Xtr, ytr)
pred = model.predict(Xte)
print("Before saving MAE:", round(mean_absolute_error(yte, pred), 4))
path = Path("california_regression_model.joblib")
joblib.dump(model, path)
print("Saved:", path.resolve())
loaded = joblib.load(path)
pred2 = loaded.predict(Xte)
print("After loading MAE:", round(mean_absolute_error(yte, pred2), 4))
print("Predictions identical:", bool((pred == pred2).all()))
# Load serialized models only from trusted sources.
