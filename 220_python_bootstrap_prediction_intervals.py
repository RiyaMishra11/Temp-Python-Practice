"""220 - Approximate prediction intervals using bootstrap Random Forest fits.
Install: numpy matplotlib scikit-learn
"""
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(42)
X = rng.uniform(0, 10, (400, 1))
y = 2.5*X[:, 0] + np.sin(1.5*X[:, 0]) + rng.normal(0, 1.2, len(X))
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=.2, random_state=42)
all_preds = []
for seed in range(30):
    ids = rng.integers(0, len(Xtr), len(Xtr))
    model = RandomForestRegressor(n_estimators=60, min_samples_leaf=3, random_state=seed, n_jobs=-1)
    model.fit(Xtr[ids], ytr[ids])
    all_preds.append(model.predict(Xte))
all_preds = np.asarray(all_preds)
lo, mid, hi = np.percentile(all_preds, [5, 50, 95], axis=0)
print("Median-prediction MAE:", round(mean_absolute_error(yte, mid), 3))
print("Approximate 5th-95th percentile coverage:", round(np.mean((yte >= lo) & (yte <= hi)), 3))
order = np.argsort(Xte[:, 0])
plt.scatter(Xte[:, 0], yte, alpha=.5, label="Actual")
plt.plot(Xte[order, 0], mid[order], label="Median prediction")
plt.fill_between(Xte[order, 0], lo[order], hi[order], alpha=.2, label="Bootstrap 5-95 percentile")
plt.xlabel("Feature"); plt.ylabel("Target"); plt.title("Bootstrap Prediction Intervals")
plt.legend(); plt.tight_layout(); plt.show()
