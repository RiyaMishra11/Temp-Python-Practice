"""222: Cross-validated regression model leaderboard.
Install: pip install scikit-learn pandas numpy
"""
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.svm import SVR

def main():
    data = fetch_california_housing()
    X, y = data.data, data.target
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    models = {
        "Linear": make_pipeline(SimpleImputer(), StandardScaler(), LinearRegression()),
        "Ridge": make_pipeline(SimpleImputer(), StandardScaler(), Ridge()),
        "Random Forest": make_pipeline(SimpleImputer(), RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)),
        "Hist Gradient Boosting": make_pipeline(SimpleImputer(), HistGradientBoostingRegressor(random_state=42)),
        "SVR": make_pipeline(SimpleImputer(), StandardScaler(), SVR(C=10))
    }
    scoring = {"mae": "neg_mean_absolute_error", "rmse": "neg_root_mean_squared_error", "r2": "r2"}
    rows = []
    for name, model in models.items():
        result = cross_validate(model, X, y, cv=cv, scoring=scoring, n_jobs=-1)
        rows.append({"model": name, "MAE": -result["test_mae"].mean(),
                     "RMSE": -result["test_rmse"].mean(), "R2": result["test_r2"].mean()})
    board = pd.DataFrame(rows).sort_values("RMSE")
    print(board.to_string(index=False, float_format=lambda x: f"{x:.4f}"))
    board.to_csv("regression_model_leaderboard.csv", index=False)

if __name__ == "__main__":
    main()
