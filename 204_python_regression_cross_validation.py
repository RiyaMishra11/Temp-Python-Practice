"""
204 - Regression Cross-Validation
Compare several regression estimators using repeated K-fold validation.

Install:
    pip install numpy pandas scikit-learn
"""
import numpy as np
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import RepeatedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

def main():
    # Fetches a public sample dataset on first run; requires internet access.
    data = fetch_california_housing()
    X, y = data.data, data.target

    models = {
        "Ridge": make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
        "Random Forest": RandomForestRegressor(
            n_estimators=120, min_samples_leaf=2, random_state=42, n_jobs=-1
        ),
        "Hist Gradient Boosting": HistGradientBoostingRegressor(random_state=42),
    }
    cv = RepeatedKFold(n_splits=5, n_repeats=2, random_state=42)
    scoring = {"mae": "neg_mean_absolute_error", "rmse": "neg_root_mean_squared_error", "r2": "r2"}

    results = []
    for name, model in models.items():
        scores = cross_validate(model, X, y, cv=cv, scoring=scoring, n_jobs=-1)
        results.append({
            "Model": name,
            "MAE mean": -scores["test_mae"].mean(),
            "MAE std": scores["test_mae"].std(),
            "RMSE mean": -scores["test_rmse"].mean(),
            "R2 mean": scores["test_r2"].mean(),
        })

    table = pd.DataFrame(results).sort_values("MAE mean")
    print("Repeated 5-fold cross-validation results:")
    print(table.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

if __name__ == "__main__":
    main()
