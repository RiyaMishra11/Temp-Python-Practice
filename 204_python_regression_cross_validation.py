"""
204 - Regression Cross-Validation
Compare regression models using repeated folds and common metrics.

Install:
    pip install numpy pandas scikit-learn
"""
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# Uses a public dataset; the first run may download it.
data = fetch_california_housing()
X, y = data.data, data.target

cv = KFold(n_splits=5, shuffle=True, random_state=42)
models = {
    "Ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
    "Random Forest": RandomForestRegressor(
        n_estimators=120, random_state=42, n_jobs=-1
    ),
    "Hist Gradient Boosting": HistGradientBoostingRegressor(random_state=42),
}
scoring = {
    "mae": "neg_mean_absolute_error",
    "rmse": "neg_root_mean_squared_error",
    "r2": "r2",
}

rows = []
for name, model in models.items():
    scores = cross_validate(model, X, y, cv=cv, scoring=scoring, n_jobs=-1)
    rows.append({
        "Model": name,
        "MAE (mean)": -scores["test_mae"].mean(),
        "RMSE (mean)": -scores["test_rmse"].mean(),
        "R2 (mean)": scores["test_r2"].mean(),
        "Fit time (s)": scores["fit_time"].mean(),
    })

results = pd.DataFrame(rows).sort_values("RMSE (mean)")
print(results.to_string(index=False, float_format=lambda value: f"{value:.3f}"))
