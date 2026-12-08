"""218 - Track regression experiments in a CSV file. Install: scikit-learn"""
import csv
from pathlib import Path
from datetime import datetime, timezone
from sklearn.datasets import make_regression
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

X, y = make_regression(n_samples=1000, n_features=10, noise=18, random_state=42)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, random_state=42)
models = [
    ("ridge", make_pipeline(StandardScaler(), Ridge(alpha=2))),
    ("random_forest", RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1))
]
rows = []
for name, model in models:
    model.fit(Xtr, ytr)
    p = model.predict(Xte)
    rows.append({"time_utc": datetime.now(timezone.utc).isoformat(), "model": name,
                 "mae": mean_absolute_error(yte, p),
                 "rmse": mean_squared_error(yte, p) ** .5, "r2": r2_score(yte, p)})
    print(rows[-1])
path = Path("experiment_results.csv")
with path.open("a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    if path.stat().st_size == 0:
        writer.writeheader()
    writer.writerows(rows)
print("Results saved to:", path.resolve())
