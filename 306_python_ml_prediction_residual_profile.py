"""306 - ML Prediction Residual Profile
Summarize residuals for a regression model and flag unusually large errors.
"""
import numpy as np
import pandas as pd
from sklearn.datasets import make_regression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

def main():
    X, y = make_regression(n_samples=500, n_features=6, noise=18, random_state=42)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )
    model = RandomForestRegressor(n_estimators=120, random_state=42)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    report = pd.DataFrame({"actual": y_test, "predicted": predictions})
    report["residual"] = report["actual"] - report["predicted"]
    report["absolute_error"] = report["residual"].abs()
    cutoff = report["absolute_error"].quantile(0.95)
    report["large_error_flag"] = report["absolute_error"] >= cutoff
    print("Residual profile")
    print(report[["residual", "absolute_error"]].describe().round(2))
    print(f"95th percentile absolute-error cutoff: {cutoff:.2f}")
    print(f"Large-error rows: {report['large_error_flag'].sum()}")
    print(report.sort_values("absolute_error", ascending=False).head(10).round(2))

if __name__ == "__main__":
    main()
